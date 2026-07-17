import { useMemo, useState, type FormEvent } from "react";
import { createInventoryFlowApi, InventoryFlowApiError } from "./api/inventoryflow";
import type { InventoryItem, LedgerEntry, OrderItem } from "./types";

const initialInventory: InventoryItem[] = [
  { sku: "SKU-AX42", name: "工业级扫码枪", available: 128, frozen: 14, threshold: 40, status: "healthy", updatedAt: "刚刚" },
  { sku: "SKU-KM18", name: "仓储标签打印纸", available: 32, frozen: 8, threshold: 50, status: "watch", updatedAt: "2 分钟前" },
  { sku: "SKU-RB09", name: "防静电周转箱", available: 7, frozen: 3, threshold: 20, status: "critical", updatedAt: "5 分钟前" }
];

const initialOrders: OrderItem[] = [
  { id: 10428, sku: "SKU-AX42", quantity: 6, status: "PENDING_PAYMENT", createdAt: "09:42:18" },
  { id: 10427, sku: "SKU-KM18", quantity: 3, status: "PAID", createdAt: "09:39:44" },
  { id: 10426, sku: "SKU-RB09", quantity: 2, status: "CANCELLED", createdAt: "09:31:07" }
];

const initialLedger: LedgerEntry[] = [
  { label: "冻结库存", detail: "订单 #10428 · SKU-AX42 · 6 件", time: "09:42:18", tone: "teal" },
  { label: "支付扣减", detail: "订单 #10427 · payment_8fd2", time: "09:39:46", tone: "amber" },
  { label: "释放库存", detail: "订单 #10426 · SKU-RB09 · 2 件", time: "09:31:09", tone: "coral" }
];

const api = createInventoryFlowApi();

function statusLabel(status: OrderItem["status"]) {
  return { PENDING_PAYMENT: "待支付", PAID: "已支付", CANCELLED: "已取消" }[status];
}

export function App() {
  const [inventory, setInventory] = useState(initialInventory);
  const [orders, setOrders] = useState(initialOrders);
  const [ledger, setLedger] = useState(initialLedger);
  const [notice, setNotice] = useState({ tone: "info", text: "当前为演示数据。连接后端后可直接执行真实库存操作。" });
  const [busy, setBusy] = useState(false);
  const [sku, setSku] = useState(initialInventory[0].sku);
  const [quantity, setQuantity] = useState(1);
  const [selectedOrder, setSelectedOrder] = useState(initialOrders[0].id);
  const [paymentId, setPaymentId] = useState("payment_demo_10428");

  const metrics = useMemo(() => ({
    available: inventory.reduce((sum, item) => sum + item.available, 0),
    frozen: inventory.reduce((sum, item) => sum + item.frozen, 0),
    pending: orders.filter((order) => order.status === "PENDING_PAYMENT").length,
    events: ledger.length
  }), [inventory, orders, ledger]);

  async function runAction(action: () => Promise<unknown>, success: string, after?: () => void) {
    setBusy(true);
    setNotice({ tone: "info", text: "正在向 InventoryFlow 服务发送请求…" });
    try {
      await action();
      after?.();
      setNotice({ tone: "success", text: success });
    } catch (error) {
      const message = error instanceof InventoryFlowApiError ? error.message : "操作失败，请稍后重试。";
      setNotice({ tone: "error", text: message });
    } finally {
      setBusy(false);
    }
  }

  function addDemoOrder(event: FormEvent) {
    event.preventDefault();
    if (quantity < 1) {
      setNotice({ tone: "error", text: "数量必须大于 0。" });
      return;
    }
    const id = Math.max(...orders.map((order) => order.id)) + 1;
    runAction(() => api.createOrder(sku, quantity), "订单请求已发送；若后端未连接，仍保留演示界面。", () => {
      setOrders((current) => [{ id, sku, quantity, status: "PENDING_PAYMENT", createdAt: "刚刚" }, ...current]);
      setSelectedOrder(id);
      setLedger((current) => [{ label: "冻结库存", detail: `订单 #${id} · ${sku} · ${quantity} 件`, time: "刚刚", tone: "teal" }, ...current]);
    });
  }

  function confirmPayment(event: FormEvent) {
    event.preventDefault();
    runAction(() => api.confirmPayment(selectedOrder, paymentId), "支付确认请求已发送。", () => {
      setOrders((current) => current.map((order) => order.id === selectedOrder ? { ...order, status: "PAID" } : order));
      setLedger((current) => [{ label: "支付扣减", detail: `订单 #${selectedOrder} · ${paymentId}`, time: "刚刚", tone: "amber" }, ...current]);
    });
  }

  function cancelOrder() {
    runAction(() => api.cancelOrder(selectedOrder), "取消请求已发送。", () => {
      setOrders((current) => current.map((order) => order.id === selectedOrder ? { ...order, status: "CANCELLED" } : order));
      setLedger((current) => [{ label: "释放库存", detail: `订单 #${selectedOrder}`, time: "刚刚", tone: "coral" }, ...current]);
    });
  }

  function refreshInventory() {
    runAction(() => api.getInventory(sku), "库存刷新请求已发送。", () => {
      setInventory((current) => current.map((item) => item.sku === sku ? { ...item, updatedAt: "刚刚" } : item));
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

          <aside className="panel action-panel"><div className="panel-heading"><div><p className="section-kicker">OPERATOR ACTIONS</p><h2>操作台</h2></div><span className="lock-label">业务校验开启</span></div><form onSubmit={addDemoOrder}><label htmlFor="sku">创建订单</label><select id="sku" value={sku} onChange={(event) => setSku(event.target.value)}><option value="SKU-AX42">SKU-AX42 · 工业级扫码枪</option><option value="SKU-KM18">SKU-KM18 · 仓储标签打印纸</option><option value="SKU-RB09">SKU-RB09 · 防静电周转箱</option></select><div className="inline-fields"><label htmlFor="quantity">数量<input id="quantity" type="number" min="1" value={quantity} onChange={(event) => setQuantity(Number(event.target.value))} /></label><button className="primary-button" type="submit" disabled={busy}>冻结库存</button></div></form><div className="action-divider" /><form onSubmit={confirmPayment}><label htmlFor="payment-id">确认支付 · 订单 #{selectedOrder}</label><input id="payment-id" value={paymentId} onChange={(event) => setPaymentId(event.target.value)} /><button className="secondary-button" type="submit" disabled={busy}>确认并扣减</button></form><button className="danger-button" type="button" onClick={cancelOrder} disabled={busy}>取消订单并释放库存</button></aside>
        </div>
      </main>
    </div>
  );
}
