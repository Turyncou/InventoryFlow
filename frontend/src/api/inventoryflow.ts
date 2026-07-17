export interface ApiClientOptions {
  baseUrl?: string;
  fetcher?: typeof fetch;
}

export class InventoryFlowApiError extends Error {
  constructor(message: string, readonly status?: number) {
    super(message);
    this.name = "InventoryFlowApiError";
  }
}

export function createInventoryFlowApi(options: ApiClientOptions = {}) {
  const baseUrl = options.baseUrl ?? "";
  const fetcher = options.fetcher ?? window.fetch.bind(window);

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    let response: Response;
    try {
      response = await fetcher(`${baseUrl}${path}`, {
        ...init,
        headers: { "Content-Type": "application/json", ...init?.headers }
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
    getInventory: (sku: string) => request<unknown>(`/api/products/${encodeURIComponent(sku)}/inventory`),
    createOrder: (sku: string, quantity: number) => request<unknown>("/api/orders", {
      method: "POST",
      body: JSON.stringify({ sku, quantity })
    }),
    confirmPayment: (orderId: number, paymentId: string) => request<unknown>("/api/payments/confirm", {
      method: "POST",
      body: JSON.stringify({ orderId, paymentId })
    }),
    cancelOrder: (orderId: number) => request<unknown>(`/api/orders/${orderId}/cancel`, { method: "POST" })
  };
}
