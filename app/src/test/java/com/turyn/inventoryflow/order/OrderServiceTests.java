package com.turyn.inventoryflow.order;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.ledger.InventoryLedger;
import com.turyn.inventoryflow.ledger.InventoryLedgerEventType;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import com.turyn.inventoryflow.product.ProductInventoryService;
import com.turyn.inventoryflow.product.ProductInventorySnapshot;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
class OrderServiceTests {

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Autowired
    private InventoryLedgerRepository ledgerRepository;

    @Test
    @Transactional
    void createsOrderAndFreezesInventoryWithLedger() {
        productInventoryService.createProductInventory("SKU-ORDER-1001", "Order Product", 10);

        OrderSnapshot order = orderService.createOrder("SKU-ORDER-1001", 3);

        assertThat(order.id()).isNotNull();
        assertThat(order.sku()).isEqualTo("SKU-ORDER-1001");
        assertThat(order.quantity()).isEqualTo(3);
        assertThat(order.status()).isEqualTo(OrderStatus.CREATED);

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-ORDER-1001");
        assertThat(inventory.availableQuantity()).isEqualTo(7);
        assertThat(inventory.frozenQuantity()).isEqualTo(3);

        List<InventoryLedger> ledgers = ledgerRepository.findByOrderId(order.id());
        assertThat(ledgers).hasSize(1);
        InventoryLedger ledger = ledgers.get(0);
        assertThat(ledger.getEventType()).isEqualTo(InventoryLedgerEventType.FREEZE);
        assertThat(ledger.getAvailableDelta()).isEqualTo(-3);
        assertThat(ledger.getFrozenDelta()).isEqualTo(3);
    }

    @Test
    @Transactional
    void rejectsOrderWhenAvailableInventoryIsInsufficient() {
        productInventoryService.createProductInventory("SKU-ORDER-1002", "Small Product", 2);

        assertThatThrownBy(() -> orderService.createOrder("SKU-ORDER-1002", 3))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("Insufficient available inventory");

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-ORDER-1002");
        assertThat(inventory.availableQuantity()).isEqualTo(2);
        assertThat(inventory.frozenQuantity()).isZero();
        assertThat(ledgerRepository.findBySku("SKU-ORDER-1002")).isEmpty();
    }

    @Test
    void concurrentOrdersDoNotOversellInventory() throws InterruptedException {
        productInventoryService.createProductInventory("SKU-ORDER-1003", "Concurrent Product", 5);
        int attempts = 10;
        CountDownLatch readyLatch = new CountDownLatch(attempts);
        CountDownLatch startLatch = new CountDownLatch(1);
        AtomicInteger successfulOrders = new AtomicInteger();
        var executor = Executors.newFixedThreadPool(attempts);

        for (int i = 0; i < attempts; i++) {
            executor.submit(() -> {
                readyLatch.countDown();
                try {
                    startLatch.await(5, TimeUnit.SECONDS);
                    orderService.createOrder("SKU-ORDER-1003", 1);
                    successfulOrders.incrementAndGet();
                } catch (BusinessException ignored) {
                    // Expected once inventory is fully frozen by competing orders.
                } catch (InterruptedException exception) {
                    Thread.currentThread().interrupt();
                }
            });
        }

        assertThat(readyLatch.await(5, TimeUnit.SECONDS)).isTrue();
        startLatch.countDown();
        executor.shutdown();
        assertThat(executor.awaitTermination(10, TimeUnit.SECONDS)).isTrue();

        ProductInventorySnapshot inventory = productInventoryService.getBySku("SKU-ORDER-1003");
        assertThat(successfulOrders.get()).isEqualTo(5);
        assertThat(inventory.availableQuantity()).isZero();
        assertThat(inventory.frozenQuantity()).isEqualTo(5);
    }
}
