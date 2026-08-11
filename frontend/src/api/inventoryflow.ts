export interface ApiClientOptions {
  baseUrl?: string;
  fetcher?: typeof fetch;
  username?: string;
  password?: string;
}

export class InventoryFlowApiError extends Error {
  constructor(message: string, readonly status?: number) {
    super(message);
    this.name = "InventoryFlowApiError";
  }
}

export interface ProductInventorySnapshot {
  sku: string;
  name: string;
  availableQuantity: number;
  frozenQuantity: number;
}

export interface OrderSnapshot {
  id: number;
  sku: string;
  quantity: number;
  status: "CREATED" | "PAID" | "CANCELLED";
}

export function createInventoryFlowApi(options: ApiClientOptions = {}) {
  const baseUrl = options.baseUrl ?? "";
  const fetcher = options.fetcher ?? window.fetch.bind(window);
  const username = options.username ?? import.meta.env.VITE_INVENTORYFLOW_USERNAME;
  const password = options.password ?? import.meta.env.VITE_INVENTORYFLOW_PASSWORD;
  const authorization = username && password
    ? `Basic ${btoa(`${username}:${password}`)}`
    : undefined;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    let response: Response;
    try {
      response = await fetcher(`${baseUrl}${path}`, {
        ...init,
        headers: {
          "Content-Type": "application/json",
          ...(authorization ? { Authorization: authorization } : {}),
          ...init?.headers
        }
      });
    } catch {
      throw new InventoryFlowApiError("无法连接后端服务，请确认 Spring Boot 已启动。");
    }

    if (!response.ok) {
      throw new InventoryFlowApiError(`后端返回 ${response.status}，请检查请求参数或服务日志。`, response.status);
    }

    return response.json() as Promise<T>;
  }

  return {
    createProduct: (sku: string, name: string, initialQuantity: number) => request<ProductInventorySnapshot>("/api/products", {
      method: "POST",
      body: JSON.stringify({ sku, name, initialQuantity })
    }),
    getInventory: (sku: string) => request<ProductInventorySnapshot>(`/api/products/${encodeURIComponent(sku)}/inventory`),
    createOrder: (sku: string, quantity: number) => request<OrderSnapshot>("/api/orders", {
      method: "POST",
      body: JSON.stringify({ sku, quantity })
    }),
    confirmPayment: (orderId: number, paymentId: string) => request<OrderSnapshot>("/api/payments/confirm", {
      method: "POST",
      body: JSON.stringify({ orderId, paymentId })
    }),
    cancelOrder: (orderId: number) => request<OrderSnapshot>(`/api/orders/${orderId}/cancel`, { method: "POST" })
  };
}
