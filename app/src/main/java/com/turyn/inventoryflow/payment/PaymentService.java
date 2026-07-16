package com.turyn.inventoryflow.payment;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.inventory.Inventory;
import com.turyn.inventoryflow.inventory.InventoryRepository;
import com.turyn.inventoryflow.ledger.InventoryLedger;
import com.turyn.inventoryflow.ledger.InventoryLedgerEventType;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import com.turyn.inventoryflow.order.InventoryOrder;
import com.turyn.inventoryflow.order.InventoryOrderRepository;
import com.turyn.inventoryflow.order.OrderSnapshot;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

@Service
public class PaymentService {

    private final PaymentConfirmationRepository paymentConfirmationRepository;
    private final InventoryOrderRepository orderRepository;
    private final InventoryRepository inventoryRepository;
    private final InventoryLedgerRepository ledgerRepository;

    public PaymentService(PaymentConfirmationRepository paymentConfirmationRepository,
            InventoryOrderRepository orderRepository, InventoryRepository inventoryRepository,
            InventoryLedgerRepository ledgerRepository) {
        this.paymentConfirmationRepository = paymentConfirmationRepository;
        this.orderRepository = orderRepository;
        this.inventoryRepository = inventoryRepository;
        this.ledgerRepository = ledgerRepository;
    }

    @Transactional
    public OrderSnapshot confirmPayment(Long orderId, String paymentId) {
        validateRequest(orderId, paymentId);
        PaymentConfirmation existingPayment = paymentConfirmationRepository.findByPaymentId(paymentId).orElse(null);
        if (existingPayment != null) {
            InventoryOrder existingOrder = orderRepository.findById(existingPayment.getOrderId())
                    .orElseThrow(() -> new BusinessException("Order does not exist"));
            return toSnapshot(existingOrder);
        }

        InventoryOrder order = orderRepository.findByIdForUpdate(orderId)
                .orElseThrow(() -> new BusinessException("Order does not exist"));
        existingPayment = paymentConfirmationRepository.findByPaymentId(paymentId).orElse(null);
        if (existingPayment != null) {
            return toSnapshot(order);
        }

        Inventory inventory = inventoryRepository.findByProductSkuForUpdate(order.getSku())
                .orElseThrow(() -> new BusinessException("Inventory does not exist"));
        order.markPaid();
        inventory.deductFrozen(order.getQuantity());
        paymentConfirmationRepository.save(new PaymentConfirmation(order.getId(), paymentId));
        ledgerRepository.save(new InventoryLedger(
                order.getId(),
                order.getSku(),
                InventoryLedgerEventType.DEDUCT,
                0,
                -order.getQuantity(),
                order.getQuantity()
        ));
        return toSnapshot(order);
    }

    private void validateRequest(Long orderId, String paymentId) {
        if (orderId == null) {
            throw new BusinessException("Order id must not be null");
        }
        if (!StringUtils.hasText(paymentId)) {
            throw new BusinessException("Payment id must not be blank");
        }
    }

    private OrderSnapshot toSnapshot(InventoryOrder order) {
        return new OrderSnapshot(order.getId(), order.getSku(), order.getQuantity(), order.getStatus());
    }
}
