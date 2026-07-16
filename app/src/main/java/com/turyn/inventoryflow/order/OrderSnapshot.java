package com.turyn.inventoryflow.order;

public record OrderSnapshot(Long id, String sku, long quantity, OrderStatus status) {
}
