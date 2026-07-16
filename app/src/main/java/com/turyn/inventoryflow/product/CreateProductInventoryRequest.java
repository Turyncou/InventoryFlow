package com.turyn.inventoryflow.product;

public record CreateProductInventoryRequest(
        String sku,
        String name,
        long initialQuantity
) {
}
