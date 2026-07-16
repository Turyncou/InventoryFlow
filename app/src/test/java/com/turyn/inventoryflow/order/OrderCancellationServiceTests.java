package com.turyn.inventoryflow.order;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.ledger.InventoryLedger;
import com.turyn.inventoryflow.ledger.InventoryLedgerEventType;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import com.turyn.inventoryflow.payment.PaymentService;
import com.turyn.inventoryflow.product.ProductInventoryService;
import com.turyn.inventoryflow.product.ProductInventorySnapshot;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
@Transactional
class OrderCancellationServiceTests {

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Autowired
    private PaymentService paymentService;

    @Autowired
    private InventoryLedgerRepository ledgerRepository;

    @Test
    void cancelsCreatedOrderAndReleasesFrozenInventoryWithLedger() {
        productInventoryService.createProductInventory("SKU-CANCEL-1001", "Cancel Product", 10);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-CANCEL-1001", 4);

        OrderSnapshot cancelledOrder = orderService.cancelOrder(createdOrder.id());

        assertThat(cancelledOrder.status()).isEqualTo(OrderStatus.CANCELLED);
        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-CANCEL-1001");
        assertThat(inventory.availableQuantity()).isEqualTo(10);
        assertThat(inventory.frozenQuantity()).isZero();

        List<InventoryLedger> ledgers = ledgerRepository.findByOrderId(createdOrder.id());
        assertThat(ledgers).extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.RELEASE);
    }

    @Test
    void rejectsCancellingPaidOrderWithoutChangingInventory() {
        productInventoryService.createProductInventory("SKU-CANCEL-1002", "Paid Product", 8);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-CANCEL-1002", 3);
        paymentService.confirmPayment(createdOrder.id(), "PAY-CANCEL-1002");

        assertThatThrownBy(() -> orderService.cancelOrder(createdOrder.id()))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("Order is not cancellable");

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-CANCEL-1002");
        assertThat(inventory.availableQuantity()).isEqualTo(5);
        assertThat(inventory.frozenQuantity()).isZero();
        assertThat(ledgerRepository.findByOrderId(createdOrder.id()))
                .extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.DEDUCT);
    }

    @Test
    void rejectsCancellingAlreadyCancelledOrder() {
        productInventoryService.createProductInventory("SKU-CANCEL-1003", "Repeated Cancel Product", 5);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-CANCEL-1003", 2);
        orderService.cancelOrder(createdOrder.id());

        assertThatThrownBy(() -> orderService.cancelOrder(createdOrder.id()))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("Order is not cancellable");

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-CANCEL-1003");
        assertThat(inventory.availableQuantity()).isEqualTo(5);
        assertThat(inventory.frozenQuantity()).isZero();
        assertThat(ledgerRepository.findByOrderId(createdOrder.id()))
                .extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.RELEASE);
    }
}
