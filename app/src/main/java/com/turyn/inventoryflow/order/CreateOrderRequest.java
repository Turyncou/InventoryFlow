package com.turyn.inventoryflow.order;

public record CreateOrderRequest(String sku, long quantity) {
}
