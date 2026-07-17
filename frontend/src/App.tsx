import { useEffect, useMemo, useState, type FormEvent } from "react";
import { createInventoryFlowApi, InventoryFlowApiError, type ProductInventorySnapshot } from "./api/inventoryflow";
import type { InventoryItem, LedgerEntry, OrderItem } from "./types";

const initialInventory: InventoryItem[] = [];
const initialOrders: OrderItem[] = [];
const initialLedger: LedgerEntry[] = [];
const demoProducts = [
  { sku: "SKU-AX42", name: "工业级扫码枪", initialQuantity: 128, threshold: 40 },
  { sku: "SKU-KM18", name: "仓储标签打印纸", initialQuantity: 64, threshold: 50 },
  { sku: "SKU-RB09", name: "防静电周转箱", initialQuantity: 24, threshold: 20 }
];

function statusLabel(status: OrderItem["status"]) {
  return { CREATED: "待支付", PAID: "已支付", CANCELLED: "已取消" }[status];
}

function toInventoryItem(snapshot: ProductInventorySnapshot, threshold: number): InventoryItem {
  const status = snapshot.availableQuantity <= Math.floor(threshold / 2)
    ? "critical"
    : snapshot.availableQuantity < threshold ? "watch" : "healthy";
  return {
    sku: snapshot.sku,
    name: snapshot.name,
    available: snapshot.availableQuantity,
    frozen: snapshot.frozenQuantity,
    threshold,
    status,
    updatedAt: "刚刚"
  };
}

type Notice = { tone: "info" | "success" | "error"; text: string };
type OrderFilter = "all" | OrderItem["status"];

export function App() {
  const api = useMemo(() => createInventoryFlowApi(), []);
  const [inventory, setInventory] = useState(initialInventory);
  const [orders, setOrders] = useState(initialOrders);
  const [ledger, setLedger] = useState(initialLedger);
  const [notice, setNotice] = useState<Notice>({ tone: "info", text: "正在加载真实库存数据…" });
  const [busy, setBusy] = useState(false);
  const [sku, setSku] = useState(demoProducts[0].sku);
  const [quantity, setQuantity] = useState(1);
  const [selectedOrder, setSelectedOrder] = useState<number | null>(null);
  const [paymentId, setPaymentId] = useState("");
  const [activeSection, setActiveSection] = useState("overview");
  const [orderFilter, setOrderFilter] = useState<OrderFilter>("all");
  const [ledgerExpanded, setLedgerExpanded] = useState(true);
  const [lastSynced, setLastSynced] = useState("--:--:--");

  async function initializeInventory(isActive: () => boolean = () => true) {
    try {
      const snapshots = await Promise.all(demoProducts.map(async (product) => {
        try {
          return await api.createProduct(product.sku, product.name, product.initialQuantity);
        } catch (error) {
          if (error instanceof InventoryFlowApiError && error.status === 400) {
            return api.getInventory(product.sku);
          }
          throw error;
        }
      }));
      if (!isActive()) return;
      setInventory(snapshots.map((snapshot, index) => toInventoryItem(snapshot, demoProducts[index].threshold)));
      setSku(demoProducts[0].sku);
      setLastSynced(new Date().toLocaleTimeString("zh-CN", { hour12: false }));
      setNotice({ tone: "success", text: "已连接后端，库存数据已就绪。" });
    } catch {
      if (isActive()) setNotice({ tone: "error", text: "无法初始化联调商品，请确认 Spring Boot 已启动。" });
    }
  }

  useEffect(() => {
    let disposed = false;
    void initializeInventory(() => !disposed);
    return () => { disposed = true; };
  }, []);

  const metrics = useMemo(() => ({
    available: inventory.reduce((sum, item) => sum + item.available, 0),
    frozen: inventory.reduce((sum, item) => sum + item.frozen, 0),
    pending: orders.filter((order) => order.status === "CREATED").length,
    events: ledger.length
  }), [inventory, orders, ledger]);

  const filteredOrders = useMemo(
    () => orderFilter === "all" ? orders : orders.filter((order) => order.status === orderFilter),
    [orders, orderFilter]
  );
  const selectedOrderItem = orders.find((order) => order.id === selectedOrder) ?? null;
  const selectedInventory = inventory.find((item) => item.sku === sku) ?? inventory[0] ?? null;
  const healthRatio = metrics.available + metrics.frozen > 0
    ? Math.round((metrics.available / (metrics.available + metrics.frozen)) * 100)
    : 0;

  function jumpTo(section: string) {
    setActiveSection(section);
    document.getElementById(section)?.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  async function runAction(action: () => Promise<unknown>, success: string, after?: (result: unknown) => void) {
    setBusy(true);
    setNotice({ tone: "info", text: "正在向 InventoryFlow 服务发送请求…" });
    try {
      const result = await action();
      after?.(result);
      setLastSynced(new Date().toLocaleTimeString("zh-CN", { hour12: false }));
      setNotice({ tone: "success", text: success });
    } catch (error) {
      const message = error instanceof InventoryFlowApiError ? error.message : "操作失败，请稍后重试。";
      setNotice({ tone: "error", text: message });
    } finally {
      setBusy(false);
    }
  }

  async function reloadInventoryItem(targetSku: string) {
    try {
      const snapshot = await api.getInventory(targetSku);
      setInventory((current) => current.map((item) => item.sku === snapshot.sku ? toInventoryItem(snapshot, item.threshold) : item));
    } catch {
      setNotice({ tone: "error", text: "库存已更新，但刷新库存视图失败。" });
    }
  }

  function addDemoOrder(event: FormEvent) {
    event.preventDefault();
    if (quantity < 1) {
      setNotice({ tone: "error", text: "数量必须大于 0。" });
      return;
    }
    runAction(() => api.createOrder(sku, quantity), "订单已创建并冻结库存。", (result) => {
      const created = result as { id: number; sku: string; quantity: number; status: OrderItem["status"] };
      setOrders((current) => [{ id: created.id, sku: created.sku, quantity: created.quantity, status: created.status, createdAt: "刚刚" }, ...current]);
      setSelectedOrder(created.id);
      setPaymentId(`payment_${created.id}`);
      setLedger((current) => [{ label: "冻结库存", detail: `订单 #${created.id} · ${created.sku} · ${created.quantity} 件`, time: "刚刚", tone: "teal" }, ...current]);
      void reloadInventoryItem(created.sku);
    });
  }

  function confirmPayment(event: FormEvent) {
    event.preventDefault();
    if (selectedOrder === null || !paymentId.trim()) {
      setNotice({ tone: "error", text: "请选择订单并填写支付流水号。" });
      return;
    }
    runAction(() => api.confirmPayment(selectedOrder, paymentId), "支付已确认并完成库存扣减。", (result) => {
      const paid = result as { id: number; status: OrderItem["status"] };
      setOrders((current) => current.map((order) => order.id === paid.id ? { ...order, status: paid.status } : order));
      setLedger((current) => [{ label: "支付扣减", detail: `订单 #${selectedOrder} · ${paymentId}`, time: "刚刚", tone: "amber" }, ...current]);
      if (selectedOrderItem) void reloadInventoryItem(selectedOrderItem.sku);
    });
  }

  function cancelOrder() {
    if (selectedOrder === null) {
      setNotice({ tone: "error", text: "请先选择一个订单。" });
      return;
    }
    runAction(() => api.cancelOrder(selectedOrder), "订单已取消并释放库存。", (result) => {
      const cancelled = result as { id: number; status: OrderItem["status"] };
      setOrders((current) => current.map((order) => order.id === cancelled.id ? { ...order, status: cancelled.status } : order));
      setLedger((current) => [{ label: "释放库存", detail: `订单 #${selectedOrder}`, time: "刚刚", tone: "coral" }, ...current]);
      if (selectedOrderItem) void reloadInventoryItem(selectedOrderItem.sku);
    });
  }

  function refreshInventory() {
    if (!selectedInventory) return;
    runAction(() => api.getInventory(selectedInventory.sku), "库存刷新请求已完成。", (result) => {
      const snapshot = result as ProductInventorySnapshot;
      setInventory((current) => current.map((item) => item.sku === snapshot.sku ? toInventoryItem(snapshot, item.threshold) : item));
    });
  }

  return (
    <div className="app-shell">
      <aside className="sidebar" aria-label="库存导航">
        <div className="brand"><span className="brand-mark">IF</span><span>InventoryFlow</span></div>
        <div className="workspace-switcher"><span className="workspace-dot" />运营工作区<span className="workspace-chevron">⌄</span></div>
        <nav aria-label="主导航">
          <button className={`nav-link ${activeSection === "overview" ? "active" : ""}`} onClick={() => jumpTo("overview")}><span className="nav-icon">◈</span>运行总览</button>
          <button className={`nav-link ${activeSection === "inventory" ? "active" : ""}`} onClick={() => jumpTo("inventory")}><span className="nav-icon">▦</span>库存池<span className="nav-count">{inventory.length}</span></button>
          <button className={`nav-link ${activeSection === "orders" ? "active" : ""}`} onClick={() => jumpTo("orders")}><span className="nav-icon">⌁</span>订单队列<span className="nav-count">{metrics.pending}</span></button>
          <button className={`nav-link ${activeSection === "ledger" ? "active" : ""}`} onClick={() => jumpTo("ledger")}><span className="nav-icon">≡</span>流水审计</button>
        </nav>
        <div className="sidebar-footer"><div className="service-state"><span className="pulse" />服务在线</div><small>API · /api</small><small>版本 · 0.1.0</small></div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div><p className="eyebrow">OPERATIONS / LIVE CONTROL</p><h1>库存运行总览</h1><p className="page-intro">掌握库存状态，快速处理订单一致性动作。</p></div>
          <div className="topbar-actions"><span className="date-chip">2026.07.17 · 周五</span><button className="icon-button" title="刷新当前库存" aria-label="刷新当前库存" onClick={refreshInventory} disabled={busy}><span aria-hidden="true">↻</span></button><button className="outline-button" onClick={() => jumpTo("orders")}>开始操作 <span aria-hidden="true">→</span></button></div>
        </header>

        <section id="overview" className="status-row" aria-label="系统状态">
          <div className={`notice ${notice.tone}`} role="status"><span className="notice-dot" /><span>{notice.text}</span>{busy && <span className="notice-loader" aria-label="处理中" />}</div>
          <span className="sync-label"><span className="live-dot" />实时同步 <strong>{lastSynced}</strong></span>
        </section>

        <section className="metric-grid" aria-label="关键指标">
          <article className="metric-card metric-primary"><div className="metric-label"><span>可用库存</span><span className="metric-delta positive">稳定</span></div><strong>{metrics.available}</strong><div className="metric-foot"><small>跨 {inventory.length} 个 SKU</small><span className="mini-bars" aria-hidden="true"><i /><i /><i /><i /><i /></span></div></article>
          <article className="metric-card metric-warning"><div className="metric-label"><span>冻结库存</span><span className="metric-delta warning">需关注</span></div><strong>{metrics.frozen}</strong><div className="metric-foot"><small>等待订单完成支付</small><span className="metric-line" aria-hidden="true" /></div></article>
          <article className="metric-card metric-danger"><div className="metric-label"><span>待支付订单</span><span className="metric-delta danger">队列中</span></div><strong>{metrics.pending}</strong><div className="metric-foot"><small>运营动作待处理</small><span className="metric-ring" aria-hidden="true">{metrics.pending}</span></div></article>
          <article className="metric-card metric-neutral"><div className="metric-label"><span>库存健康度</span><span className="metric-delta">实时</span></div><strong>{healthRatio}<em>%</em></strong><div className="metric-progress"><span style={{ width: `${healthRatio}%` }} /></div><small>可用库存 / 总库存</small></article>
        </section>

        <div className="dashboard-grid">
          <section id="inventory" className="panel inventory-panel">
            <div className="panel-heading"><div><p className="section-kicker">INVENTORY POOL</p><h2>库存池</h2><p className="panel-subtitle">选择商品查看库存水位与最近动作</p></div><button className="text-button" onClick={refreshInventory} disabled={busy || !selectedInventory}><span aria-hidden="true">↻</span> 刷新数据</button></div>
            <div className="inventory-table-wrap"><table><caption className="sr-only">商品库存与冻结数量</caption><thead><tr><th>商品</th><th>可用</th><th>冻结</th><th>水位</th><th>状态</th></tr></thead><tbody>{inventory.map((item) => { const level = Math.min(100, Math.round((item.available / (item.available + item.frozen || 1)) * 100)); return <tr className={selectedInventory?.sku === item.sku ? "selected" : ""} key={item.sku}><td><button className="inventory-select" onClick={() => setSku(item.sku)} aria-pressed={selectedInventory?.sku === item.sku}><span className="product-avatar">{item.name.slice(0, 1)}</span><span><strong>{item.name}</strong><small>{item.sku} · {item.updatedAt}更新</small></span></button></td><td className="number-cell">{item.available}</td><td className="number-cell muted-number">{item.frozen}</td><td><div className="stock-level"><span><i style={{ width: `${level}%` }} /></span><small>{level}%</small></div></td><td><span className={`status-tag ${item.status}`}>{item.status === "healthy" ? "稳定" : item.status === "watch" ? "关注" : "告警"}</span></td></tr>; })}</tbody></table></div>
            <div className="inventory-detail"><div><span className="detail-label">当前选中商品</span><strong>{selectedInventory?.name ?? "等待库存数据"}</strong><small>{selectedInventory?.sku ?? "—"} · 阈值 {selectedInventory?.threshold ?? "—"}</small></div><div className="detail-stats"><span>可用 <strong>{selectedInventory?.available ?? "—"}</strong></span><span>冻结 <strong>{selectedInventory?.frozen ?? "—"}</strong></span></div></div>
          </section>

          <aside className="panel command-panel" aria-label="库存操作台">
            <div className="panel-heading"><div><p className="section-kicker">OPERATOR ACTIONS</p><h2>操作台</h2><p className="panel-subtitle">动作会直接写入库存与流水</p></div><span className="secure-label"><span>✓</span> 已校验</span></div>
            <form onSubmit={addDemoOrder} className="action-form"><label htmlFor="sku">创建订单</label><select id="sku" value={sku} onChange={(event) => setSku(event.target.value)} disabled={busy || inventory.length === 0}>{inventory.map((item) => <option value={item.sku} key={item.sku}>{item.sku} · {item.name}</option>)}</select><div className="inline-fields"><label htmlFor="quantity">数量<input id="quantity" type="number" min="1" value={quantity} onChange={(event) => setQuantity(Number(event.target.value))} /></label><button className="primary-button" type="submit" disabled={busy || inventory.length === 0}><span aria-hidden="true">＋</span>冻结库存</button></div></form>
            <div className="action-divider" />
            <form onSubmit={confirmPayment} className="action-form"><label htmlFor="payment-id">确认支付 <span>订单 #{selectedOrder ?? "—"}</span></label><input id="payment-id" value={paymentId} placeholder="输入支付流水号" onChange={(event) => setPaymentId(event.target.value)} disabled={busy || selectedOrder === null} /><button className="secondary-button" type="submit" disabled={busy || selectedOrder === null}><span aria-hidden="true">✓</span>确认并扣减</button></form>
            <button className="danger-button" type="button" onClick={cancelOrder} disabled={busy || selectedOrder === null}><span aria-hidden="true">×</span>取消订单并释放库存</button>
            <div className="selected-order-note">{selectedOrderItem ? <><span className="note-pulse" />当前处理 <strong>#{selectedOrderItem.id}</strong> · {statusLabel(selectedOrderItem.status)}</> : <>从订单队列选择一个订单开始处理</>}</div>
          </aside>

          <section id="orders" className="panel orders-panel">
            <div className="panel-heading orders-heading"><div><p className="section-kicker">ORDER QUEUE</p><h2>订单队列</h2><p className="panel-subtitle">点击订单，操作台会同步切换上下文</p></div><div className="filter-tabs" role="group" aria-label="订单筛选">{(["all", "CREATED", "PAID", "CANCELLED"] as OrderFilter[]).map((filter) => <button key={filter} className={orderFilter === filter ? "active" : ""} onClick={() => setOrderFilter(filter)}>{filter === "all" ? "全部" : statusLabel(filter)}</button>)}</div></div>
            <div className="order-list">{filteredOrders.length === 0 ? <div className="empty-state"><span>⌁</span><strong>暂无订单</strong><small>创建一个订单后，它会出现在这里。</small></div> : filteredOrders.map((order) => <button className={`order-row ${selectedOrder === order.id ? "selected" : ""}`} key={order.id} onClick={() => { setSelectedOrder(order.id); setPaymentId(`payment_${order.id}`); }}><span className="order-id">#{order.id}</span><span className="order-main"><strong>{order.sku}</strong><small>{order.quantity} 件 · {order.createdAt}</small></span><span className={`order-status ${order.status.toLowerCase()}`}>{statusLabel(order.status)}</span><span className="row-arrow" aria-hidden="true">→</span></button>)}</div>
          </section>

          <section id="ledger" className={`panel ledger-panel ${ledgerExpanded ? "expanded" : "collapsed"}`}>
            <div className="panel-heading"><div><p className="section-kicker">AUDIT TRAIL</p><h2>最近流水</h2><p className="panel-subtitle">每一次库存变化都可追溯</p></div><button className="icon-button small" title={ledgerExpanded ? "收起流水" : "展开流水"} aria-label={ledgerExpanded ? "收起流水" : "展开流水"} onClick={() => setLedgerExpanded((value) => !value)}><span aria-hidden="true">{ledgerExpanded ? "⌃" : "⌄"}</span></button></div>
            {ledgerExpanded && <div className="timeline">{ledger.length === 0 ? <div className="empty-state compact"><span>≡</span><strong>等待第一条流水</strong></div> : ledger.map((entry, index) => <div className="timeline-item" key={`${entry.label}-${entry.time}-${index}`}><span className={`timeline-dot ${entry.tone}`} /><div><strong>{entry.label}</strong><p>{entry.detail}</p></div><time>{entry.time}</time></div>)}</div>}
          </section>
        </div>
      </main>
    </div>
  );
}
