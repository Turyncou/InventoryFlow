import { render, screen, waitFor } from "@testing-library/react";
import { vi } from "vitest";
import { App } from "./App";

describe("InventoryFlow console", () => {
  it("initializes real inventory data before enabling order actions", async () => {
    const fetchMock = vi.spyOn(window, "fetch").mockImplementation(async (input, init) => {
      const url = String(input);
      const body = init?.body ? JSON.parse(String(init.body)) : undefined;
      const sku = body?.sku ?? decodeURIComponent(url.split("/")[4] ?? "SKU-AX42");
      const name = body?.name ?? "工业级扫码枪";
      return new Response(JSON.stringify({
        sku,
        name,
        availableQuantity: body?.initialQuantity ?? 128,
        frozenQuantity: 0
      }), { status: 200, headers: { "Content-Type": "application/json" } });
    });

    render(<App />);

    expect(screen.getByRole("heading", { name: "库存运行总览" })).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "库存池" })).toBeInTheDocument();
    await waitFor(() => expect(screen.getByRole("option", { name: /SKU-AX42/ })).toBeInTheDocument());
    expect(screen.queryByText(/订单 #10428/)).not.toBeInTheDocument();
    expect(screen.getByRole("button", { name: "冻结库存" })).toBeEnabled();
    fetchMock.mockRestore();
  });
});
