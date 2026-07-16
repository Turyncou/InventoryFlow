package com.turyn.inventoryflow.order;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.inventory.Inventory;
import com.turyn.inventoryflow.inventory.InventoryRepository;
import com.turyn.inventoryflow.ledger.InventoryLedger;
import com.turyn.inventoryflow.ledger.InventoryLedgerEventType;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

@Service
public class OrderService {

    private final InventoryRepository inventoryRepository;
    private final InventoryOrderRepository orderRepository;
    private final InventoryLedgerRepository ledgerRepository;

    public OrderService(InventoryRepository inventoryRepository, InventoryOrderRepository orderRepository,
            InventoryLedgerRepository ledgerRepository) {
        this.inventoryRepository = inventoryRepository;
        this.orderRepository = orderRepository;
        this.ledgerRepository = ledgerRepository;
    }

    @Transactional
    public OrderSnapshot createOrder(String sku, long quantity) {
        validateRequest(sku, quantity);
        Inventory inventory = inventoryRepository.findByProductSkuForUpdate(sku)
                .orElseThrow(() -> new BusinessException("Product does not exist"));
        inventory.freeze(quantity);

        InventoryOrder order = orderRepository.saveAndFlush(new InventoryOrder(sku, quantity));
        ledgerRepository.save(new InventoryLedger(
                order.getId(),
                sku,
                InventoryLedgerEventType.FREEZE,
                -quantity,
                quantity,
                quantity
        ));
        return toSnapshot(order);
    }

    @Transactional
    public OrderSnapshot cancelOrder(Long orderId) {
        if (orderId == null) {
            throw new BusinessException("Order id must not be null");
        }
        InventoryOrder order = orderRepository.findByIdForUpdate(orderId)
                .orElseThrow(() -> new BusinessException("Order does not exist"));
        Inventory inventory = inventoryRepository.findByProductSkuForUpdate(order.getSku())
                .orElseThrow(() -> new BusinessException("Inventory does not exist"));

        order.cancel();
        inventory.releaseFrozen(order.getQuantity());
        ledgerRepository.save(new InventoryLedger(
                order.getId(),
                order.getSku(),
                InventoryLedgerEventType.RELEASE,
                order.getQuantity(),
                -order.getQuantity(),
                order.getQuantity()
        ));
        return toSnapshot(order);
    }

    private void validateRequest(String sku, long quantity) {
        if (!StringUtils.hasText(sku)) {
            throw new BusinessException("SKU must not be blank");
        }
        if (quantity <= 0) {
            throw new BusinessException("Order quantity must be positive");
        }
    }

    private OrderSnapshot toSnapshot(InventoryOrder order) {
        return new OrderSnapshot(order.getId(), order.getSku(), order.getQuantity(), order.getStatus());
    }
}
