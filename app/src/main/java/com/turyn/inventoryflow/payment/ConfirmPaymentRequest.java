package com.turyn.inventoryflow.payment;

public record ConfirmPaymentRequest(Long orderId, String paymentId) {
}
