package com.turyn.inventoryflow.ledger;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

import java.time.Instant;

@Entity
@Table(name = "inventory_ledger")
public class InventoryLedger {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "order_id", nullable = false)
    private Long orderId;

    @Column(nullable = false, length = 64)
    private String sku;

    @Enumerated(EnumType.STRING)
    @Column(name = "event_type", nullable = false, length = 32)
    private InventoryLedgerEventType eventType;

    @Column(name = "available_delta", nullable = false)
    private long availableDelta;

    @Column(name = "frozen_delta", nullable = false)
    private long frozenDelta;

    @Column(name = "quantity", nullable = false)
    private long quantity;

    @Column(name = "created_at", nullable = false)
    private Instant createdAt;

    protected InventoryLedger() {
    }

    public InventoryLedger(Long orderId, String sku, InventoryLedgerEventType eventType,
            long availableDelta, long frozenDelta, long quantity) {
        this.orderId = orderId;
        this.sku = sku;
        this.eventType = eventType;
        this.availableDelta = availableDelta;
        this.frozenDelta = frozenDelta;
        this.quantity = quantity;
        this.createdAt = Instant.now();
    }

    public Long getId() {
        return id;
    }

    public Long getOrderId() {
        return orderId;
    }

    public String getSku() {
        return sku;
    }

    public InventoryLedgerEventType getEventType() {
        return eventType;
    }

    public long getAvailableDelta() {
        return availableDelta;
    }

    public long getFrozenDelta() {
        return frozenDelta;
    }

    public long getQuantity() {
        return quantity;
    }

    public Instant getCreatedAt() {
        return createdAt;
    }
}
