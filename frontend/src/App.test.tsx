import { render, screen } from "@testing-library/react";
import { App } from "./App";

describe("InventoryFlow console", () => {
  it("renders the operational overview and initial states", () => {
    render(<App />);

    expect(screen.getByRole("heading", { name: "库存运行总览" })).toBeInTheDocument();
    expect(screen.getByRole("heading", { name: "库存池" })).toBeInTheDocument();
    expect(screen.getByText("订单 #10428 · SKU-AX42 · 6 件")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "冻结库存" })).toBeEnabled();
  });
});
