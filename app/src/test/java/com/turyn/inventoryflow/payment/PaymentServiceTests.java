package com.turyn.inventoryflow.payment;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.ledger.InventoryLedger;
import com.turyn.inventoryflow.ledger.InventoryLedgerEventType;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import com.turyn.inventoryflow.order.OrderService;
import com.turyn.inventoryflow.order.OrderSnapshot;
import com.turyn.inventoryflow.order.OrderStatus;
import com.turyn.inventoryflow.product.ProductInventoryService;
import com.turyn.inventoryflow.product.ProductInventorySnapshot;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
class PaymentServiceTests {

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Autowired
    private PaymentService paymentService;

    @Autowired
    private InventoryLedgerRepository ledgerRepository;

    @Test
    void confirmsPaymentAndDeductsFrozenInventoryWithLedger() {
        productInventoryService.createProductInventory("SKU-PAY-1001", "Payment Product", 10);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-PAY-1001", 4);

        OrderSnapshot paidOrder = paymentService.confirmPayment(createdOrder.id(), "PAY-1001");

        assertThat(paidOrder.status()).isEqualTo(OrderStatus.PAID);
        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-PAY-1001");
        assertThat(inventory.availableQuantity()).isEqualTo(6);
        assertThat(inventory.frozenQuantity()).isZero();

        List<InventoryLedger> ledgers = ledgerRepository.findByOrderId(createdOrder.id());
        assertThat(ledgers).extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.DEDUCT);
    }

    @Test
    void repeatedPaymentIdentifierIsIdempotent() {
        productInventoryService.createProductInventory("SKU-PAY-1002", "Repeated Payment Product", 8);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-PAY-1002", 3);

        OrderSnapshot firstResult = paymentService.confirmPayment(createdOrder.id(), "PAY-1002");
        OrderSnapshot secondResult = paymentService.confirmPayment(createdOrder.id(), "PAY-1002");

        assertThat(firstResult.status()).isEqualTo(OrderStatus.PAID);
        assertThat(secondResult.status()).isEqualTo(OrderStatus.PAID);
        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-PAY-1002");
        assertThat(inventory.availableQuantity()).isEqualTo(5);
        assertThat(inventory.frozenQuantity()).isZero();
        assertThat(ledgerRepository.findByOrderId(createdOrder.id()))
                .extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.DEDUCT);
    }

    @Test
    void concurrentRepeatedPaymentIdentifierDeductsOnce() throws InterruptedException {
        productInventoryService.createProductInventory("SKU-PAY-1004", "Concurrent Payment Product", 7);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-PAY-1004", 3);
        int attempts = 8;
        CountDownLatch readyLatch = new CountDownLatch(attempts);
        CountDownLatch startLatch = new CountDownLatch(1);
        AtomicInteger successfulCallbacks = new AtomicInteger();
        var executor = Executors.newFixedThreadPool(attempts);

        for (int i = 0; i < attempts; i++) {
            executor.submit(() -> {
                readyLatch.countDown();
                try {
                    startLatch.await(5, TimeUnit.SECONDS);
                    paymentService.confirmPayment(createdOrder.id(), "PAY-1004");
                    successfulCallbacks.incrementAndGet();
                } catch (InterruptedException exception) {
                    Thread.currentThread().interrupt();
                }
            });
        }

        assertThat(readyLatch.await(5, TimeUnit.SECONDS)).isTrue();
        startLatch.countDown();
        executor.shutdown();
        assertThat(executor.awaitTermination(10, TimeUnit.SECONDS)).isTrue();

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-PAY-1004");
        assertThat(successfulCallbacks.get()).isEqualTo(attempts);
        assertThat(inventory.availableQuantity()).isEqualTo(4);
        assertThat(inventory.frozenQuantity()).isZero();
        assertThat(ledgerRepository.findByOrderId(createdOrder.id()))
                .extracting(InventoryLedger::getEventType)
                .containsExactly(InventoryLedgerEventType.FREEZE, InventoryLedgerEventType.DEDUCT);
    }

    @Test
    void rejectsDifferentPaymentForPaidOrder() {
        productInventoryService.createProductInventory("SKU-PAY-1003", "Different Payment Product", 6);
        OrderSnapshot createdOrder = orderService.createOrder("SKU-PAY-1003", 2);
        paymentService.confirmPayment(createdOrder.id(), "PAY-1003-A");

        assertThatThrownBy(() -> paymentService.confirmPayment(createdOrder.id(), "PAY-1003-B"))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("Order is not payable");
    }
}
