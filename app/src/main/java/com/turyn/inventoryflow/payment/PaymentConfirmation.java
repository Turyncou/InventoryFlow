package com.turyn.inventoryflow.payment;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import jakarta.persistence.UniqueConstraint;

import java.time.Instant;

@Entity
@Table(name = "payment_confirmation",
        uniqueConstraints = @UniqueConstraint(name = "uk_payment_confirmation_payment_id", columnNames = "payment_id"))
public class PaymentConfirmation {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "order_id", nullable = false)
    private Long orderId;

    @Column(name = "payment_id", nullable = false, length = 96)
    private String paymentId;

    @Column(name = "created_at", nullable = false)
    private Instant createdAt;

    protected PaymentConfirmation() {
    }

    public PaymentConfirmation(Long orderId, String paymentId) {
        this.orderId = orderId;
        this.paymentId = paymentId;
        this.createdAt = Instant.now();
    }

    public Long getOrderId() {
        return orderId;
    }

    public String getPaymentId() {
        return paymentId;
    }
}
