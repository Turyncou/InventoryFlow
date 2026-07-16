package com.turyn.inventoryflow.product;

public record ProductInventorySnapshot(
        String sku,
        String name,
        long availableQuantity,
        long frozenQuantity
) {
}
