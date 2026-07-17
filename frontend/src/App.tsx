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

export function App() {
  const api = useMemo(() => createInventoryFlowApi(), []);
  const [inventory, setInventory] = useState(initialInventory);
  const [orders, setOrders] = useState(initialOrders);
  const [ledger, setLedger] = useState(initialLedger);
  const [notice, setNotice] = useState({ tone: "info", text: "正在加载真实库存数据…" });
  const [busy, setBusy] = useState(false);
  const [sku, setSku] = useState(demoProducts[0].sku);
  const [quantity, setQuantity] = useState(1);
  const [selectedOrder, setSelectedOrder] = useState<number | null>(null);
  const [paymentId, setPaymentId] = useState("");

  useEffect(() => {
    let disposed = false;
    async function initializeInventory() {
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
        if (!disposed) {
          setInventory(snapshots.map((snapshot, index) => toInventoryItem(snapshot, demoProducts[index].threshold)));
          setSku(demoProducts[0].sku);
          setNotice({ tone: "success", text: "已连接后端，库存数据已就绪。" });
        }
      } catch {
        if (!disposed) {
          setNotice({ tone: "error", text: "无法初始化联调商品，请确认 Spring Boot 已启动。" });
        }
      }
    }
    void initializeInventory();
    return () => { disposed = true; };
  }, []);

  const metrics = useMemo(() => ({
    available: inventory.reduce((sum, item) => sum + item.available, 0),
    frozen: inventory.reduce((sum, item) => sum + item.frozen, 0),
    pending: orders.filter((order) => order.status === "CREATED").length,
    events: ledger.length
  }), [inventory, orders, ledger]);

  async function runAction(action: () => Promise<unknown>, success: string, after?: (result: unknown) => void) {
    setBusy(true);
    setNotice({ tone: "info", text: "正在向 InventoryFlow 服务发送请求…" });
    try {
      const result = await action();
      after?.(result);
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
      const selected = orders.find((order) => order.id === paid.id);
      if (selected) void reloadInventoryItem(selected.sku);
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
      const selected = orders.find((order) => order.id === cancelled.id);
      if (selected) void reloadInventoryItem(selected.sku);
    });
  }

  function refreshInventory() {
    runAction(() => api.getInventory(sku), "库存刷新请求已发送。", (result) => {
      const snapshot = result as ProductInventorySnapshot;
      setInventory((current) => current.map((item) => item.sku === snapshot.sku ? toInventoryItem(snapshot, item.threshold) : item));
    });
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><span className="brand-mark">IF</span><span>InventoryFlow</span></div>
        <p className="sidebar-caption">一致性控制台 <span>0.1.0</span></p>
        <nav aria-label="主导航">
          <a className="nav-link active" href="#overview"><span>01</span>运行总览</a>
          <a className="nav-link" href="#inventory"><span>02</span>库存池</a>
          <a className="nav-link" href="#orders"><span>03</span>订单队列</a>
          <a className="nav-link" href="#ledger"><span>04</span>流水审计</a>
        </nav>
        <div className="sidebar-footer"><span className="pulse" />服务状态 <strong>演示模式</strong><small>后端地址 /api</small></div>
      </aside>

      <main className="main-content">
        <header className="topbar"><div><p className="eyebrow">OPERATIONS / LIVE VIEW</p><h1>库存运行总览</h1></div><div className="topbar-meta"><span className="date-chip">2026 · 07 · 17</span><button className="outline-button" onClick={() => setNotice({ tone: "info", text: "已恢复演示数据，可继续进行操作演练。" })}>恢复演示数据</button></div></header>

        <section id="overview" className="status-row" aria-label="系统状态">
          <div className={`notice ${notice.tone}`} role="status"><span className="notice-dot" /><span>{notice.text}</span></div>
          <span className="sync-label">最后同步 <strong>09:42:18</strong></span>
        </section>

        <section className="metric-grid" aria-label="关键指标">
          <article className="metric-card accent-teal"><span>可用库存</span><strong>{metrics.available}</strong><small>跨 3 个 SKU</small></article>
          <article className="metric-card accent-amber"><span>冻结库存</span><strong>{metrics.frozen}</strong><small>等待订单完成支付</small></article>
          <article className="metric-card accent-coral"><span>待支付订单</span><strong>{metrics.pending}</strong><small>需要运营关注</small></article>
          <article className="metric-card accent-ink"><span>流水事件</span><strong>{metrics.events}</strong><small>本次演示会话</small></article>
        </section>

        <div className="content-grid">
          <section id="inventory" className="panel inventory-panel"><div className="panel-heading"><div><p className="section-kicker">INVENTORY POOL</p><h2>库存池</h2></div><button className="text-button" onClick={refreshInventory} disabled={busy}>刷新库存 <span>↻</span></button></div><div className="table-wrap"><table><caption className="sr-only">商品库存与冻结数量</caption><thead><tr><th>商品</th><th>可用</th><th>冻结</th><th>阈值</th><th>状态</th></tr></thead><tbody>{inventory.map((item) => <tr key={item.sku}><td><strong>{item.name}</strong><small>{item.sku} · {item.updatedAt}更新</small></td><td className="number-cell">{item.available}</td><td className="number-cell muted-number">{item.frozen}</td><td className="number-cell muted-number">{item.threshold}</td><td><span className={`status-tag ${item.status}`}>{item.status === "healthy" ? "稳定" : item.status === "watch" ? "关注" : "告警"}</span></td></tr>)}</tbody></table></div></section>

          <section id="orders" className="panel orders-panel"><div className="panel-heading"><div><p className="section-kicker">ORDER QUEUE</p><h2>订单队列</h2></div><span className="count-badge">{orders.length} 条</span></div><div className="order-list">{orders.map((order) => <button className={`order-row ${selectedOrder === order.id ? "selected" : ""}`} key={order.id} onClick={() => setSelectedOrder(order.id)}><span className="order-id">#{order.id}</span><span className="order-main"><strong>{order.sku}</strong><small>{order.quantity} 件 · {order.createdAt}</small></span><span className={`order-status ${order.status.toLowerCase()}`}>{statusLabel(order.status)}</span></button>)}</div></section>

          <section id="ledger" className="panel ledger-panel"><div className="panel-heading"><div><p className="section-kicker">AUDIT TRAIL</p><h2>最近流水</h2></div><span className="tiny-label">不可变记录</span></div><div className="timeline">{ledger.map((entry, index) => <div className="timeline-item" key={`${entry.label}-${entry.time}-${index}`}><span className={`timeline-dot ${entry.tone}`} /><div><strong>{entry.label}</strong><p>{entry.detail}</p></div><time>{entry.time}</time></div>)}</div></section>

          <aside className="panel action-panel"><div className="panel-heading"><div><p className="section-kicker">OPERATOR ACTIONS</p><h2>操作台</h2></div><span className="lock-label">业务校验开启</span></div><form onSubmit={addDemoOrder}><label htmlFor="sku">创建订单</label><select id="sku" value={sku} onChange={(event) => setSku(event.target.value)} disabled={busy || inventory.length === 0}>{inventory.map((item) => <option value={item.sku} key={item.sku}>{item.sku} · {item.name}</option>)}</select><div className="inline-fields"><label htmlFor="quantity">数量<input id="quantity" type="number" min="1" value={quantity} onChange={(event) => setQuantity(Number(event.target.value))} /></label><button className="primary-button" type="submit" disabled={busy || inventory.length === 0}>冻结库存</button></div></form><div className="action-divider" /><form onSubmit={confirmPayment}><label htmlFor="payment-id">确认支付 · 订单 #{selectedOrder ?? "—"}</label><input id="payment-id" value={paymentId} onChange={(event) => setPaymentId(event.target.value)} disabled={busy || selectedOrder === null} /><button className="secondary-button" type="submit" disabled={busy || selectedOrder === null}>确认并扣减</button></form><button className="danger-button" type="button" onClick={cancelOrder} disabled={busy || selectedOrder === null}>取消订单并释放库存</button></aside>
        </div>
      </main>
    </div>
  );
}
