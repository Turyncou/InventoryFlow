package com.turyn.inventoryflow.inventory;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.product.Product;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.OneToOne;
import jakarta.persistence.Table;

@Entity
@Table(name = "inventory")
public class Inventory {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @OneToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "product_id", nullable = false, unique = true)
    private Product product;

    @Column(name = "available_quantity", nullable = false)
    private long availableQuantity;

    @Column(name = "frozen_quantity", nullable = false)
    private long frozenQuantity;

    protected Inventory() {
    }

    public Inventory(Product product, long availableQuantity) {
        if (availableQuantity < 0) {
            throw new BusinessException("Initial quantity must not be negative");
        }
        this.product = product;
        this.availableQuantity = availableQuantity;
        this.frozenQuantity = 0;
    }

    public Product getProduct() {
        return product;
    }

    public long getAvailableQuantity() {
        return availableQuantity;
    }

    public long getFrozenQuantity() {
        return frozenQuantity;
    }

    public void freeze(long quantity) {
        if (quantity <= 0) {
            throw new BusinessException("Freeze quantity must be positive");
        }
        if (availableQuantity < quantity) {
            throw new BusinessException("Insufficient available inventory");
        }
        availableQuantity -= quantity;
        frozenQuantity += quantity;
    }

    public void deductFrozen(long quantity) {
        if (quantity <= 0) {
            throw new BusinessException("Deduct quantity must be positive");
        }
        if (frozenQuantity < quantity) {
            throw new BusinessException("Insufficient frozen inventory");
        }
        frozenQuantity -= quantity;
    }

    public void releaseFrozen(long quantity) {
        if (quantity <= 0) {
            throw new BusinessException("Release quantity must be positive");
        }
        if (frozenQuantity < quantity) {
            throw new BusinessException("Insufficient frozen inventory");
        }
        frozenQuantity -= quantity;
        availableQuantity += quantity;
    }
}
