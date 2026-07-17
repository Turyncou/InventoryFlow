import AxeBuilder from "@axe-core/playwright";
import { expect, test, type Page } from "@playwright/test";

async function mockInventoryApi(page: Page) {
  await page.route("**/api/**", async (route) => {
    const request = route.request();
    const url = new URL(request.url());
    const body = request.postDataJSON() as Record<string, unknown> | null;
    const sku = String(body?.sku ?? decodeURIComponent(url.pathname.split("/")[3] ?? "SKU-AX42"));
    const products: Record<string, { name: string; quantity: number }> = {
      "SKU-AX42": { name: "工业级扫码枪", quantity: 128 },
      "SKU-KM18": { name: "仓储标签打印纸", quantity: 64 },
      "SKU-RB09": { name: "防静电周转箱", quantity: 24 }
    };
    const product = products[sku] ?? products["SKU-AX42"];
    const snapshot = { sku, name: String(body?.name ?? product.name), availableQuantity: Number(body?.initialQuantity ?? product.quantity), frozenQuantity: 0 };

    if (request.method() === "POST" && url.pathname === "/api/products") {
      await route.fulfill({ json: snapshot });
      return;
    }
    if (request.method() === "GET" && url.pathname.includes("/inventory")) {
      await route.fulfill({ json: snapshot });
      return;
    }
    if (request.method() === "POST" && url.pathname === "/api/orders") {
      await route.fulfill({ json: { id: 10428, sku, quantity: Number(body?.quantity ?? 1), status: "CREATED" } });
      return;
    }
    if (request.method() === "POST" && url.pathname === "/api/payments/confirm") {
      await route.fulfill({ json: { id: Number(body?.orderId ?? 10428), sku: "SKU-AX42", quantity: 1, status: "PAID" } });
      return;
    }
    if (request.method() === "POST" && url.pathname.endsWith("/cancel")) {
      await route.fulfill({ json: { id: Number(url.pathname.split("/")[3]), sku: "SKU-AX42", quantity: 1, status: "CANCELLED" } });
      return;
    }
    await route.continue();
  });
}

test.beforeEach(async ({ page }) => {
  await mockInventoryApi(page);
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "库存运行总览" })).toBeVisible();
  await expect(page.getByRole("button", { name: "冻结库存" })).toBeEnabled();
});

test("desktop operator flow keeps inventory and order context connected", async ({ page }, testInfo) => {
  await page.getByRole("button", { name: /仓储标签打印纸/ }).click();
  await expect(page.getByText(/阈值 50/)).toBeVisible();

  await page.getByRole("button", { name: "冻结库存" }).click();
  const order = page.getByRole("button", { name: /#10428/ });
  await expect(order).toBeVisible();
  await order.click();
  await expect(page.getByRole("button", { name: "确认并扣减" })).toBeEnabled();
  await page.screenshot({ path: testInfo.outputPath("desktop-operations-console.png"), fullPage: true });
});

test("mobile navigation and audit controls remain usable", async ({ page }, testInfo) => {
  await expect(page.getByRole("button", { name: "流水审计" })).toBeVisible();
  await page.getByRole("button", { name: "收起流水" }).click();
  await expect(page.getByRole("button", { name: "展开流水" })).toBeVisible();
  await page.screenshot({ path: testInfo.outputPath("mobile-operations-console.png"), fullPage: true });
});

test("page has no automated axe accessibility violations", async ({ page }) => {
  const results = await new AxeBuilder({ page }).analyze();
  expect(results.violations).toEqual([]);
});
