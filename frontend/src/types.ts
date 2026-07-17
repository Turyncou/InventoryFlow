export type InventoryStatus = "healthy" | "watch" | "critical";

export interface InventoryItem {
  sku: string;
  name: string;
  available: number;
  frozen: number;
  threshold: number;
  status: InventoryStatus;
  updatedAt: string;
}

export type OrderStatus = "PENDING_PAYMENT" | "PAID" | "CANCELLED";

export interface OrderItem {
  id: number;
  sku: string;
  quantity: number;
  status: OrderStatus;
  createdAt: string;
}

export interface LedgerEntry {
  label: string;
  detail: string;
  time: string;
  tone: "teal" | "amber" | "coral";
}
