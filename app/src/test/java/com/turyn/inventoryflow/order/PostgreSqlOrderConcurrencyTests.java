package com.turyn.inventoryflow.order;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.ledger.InventoryLedgerRepository;
import com.turyn.inventoryflow.product.ProductInventoryService;
import com.turyn.inventoryflow.product.ProductInventorySnapshot;
import org.junit.jupiter.api.AfterAll;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Tag;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.testcontainers.containers.PostgreSQLContainer;

import java.util.concurrent.CountDownLatch;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;

import static org.assertj.core.api.Assertions.assertThat;

@SpringBootTest
@Tag("production-db")
class PostgreSqlOrderConcurrencyTests {

    private static final String SKU = "SKU-POSTGRES-LOCK-1001";
    private static final String PROJECT_DATABASE_URL =
            "jdbc:postgresql://localhost:55432/inventoryflow_test";
    private static final String PROJECT_DATABASE_USERNAME = "inventoryflow_test";

    private static final PostgreSQLContainer<?> POSTGRES = new PostgreSQLContainer<>("postgres:16-alpine")
            .withDatabaseName("inventoryflow")
            .withUsername("inventoryflow")
            .withPassword("inventoryflow");

    private static final boolean CONTAINER_STARTED;
    private static final String JDBC_URL;
    private static final String DATABASE_USERNAME;
    private static final String DATABASE_PASSWORD;

    static {
        boolean started = false;
        String jdbcUrl;
        String username;
        String password;
        try {
            POSTGRES.start();
            started = true;
            jdbcUrl = POSTGRES.getJdbcUrl();
            username = POSTGRES.getUsername();
            password = POSTGRES.getPassword();
        } catch (IllegalStateException containerFailure) {
            jdbcUrl = System.getenv("INVENTORYFLOW_POSTGRES_URL");
            username = System.getenv("INVENTORYFLOW_POSTGRES_USER");
            password = System.getenv("INVENTORYFLOW_POSTGRES_PASSWORD");
            if (!PROJECT_DATABASE_URL.equals(jdbcUrl)
                    || !PROJECT_DATABASE_USERNAME.equals(username)
                    || password == null || password.isBlank()) {
                throw containerFailure;
            }
        }
        CONTAINER_STARTED = started;
        JDBC_URL = jdbcUrl;
        DATABASE_USERNAME = username;
        DATABASE_PASSWORD = password;
    }

    @AfterAll
    static void stopContainer() {
        if (CONTAINER_STARTED) {
            POSTGRES.stop();
        }
    }

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Autowired
    private InventoryLedgerRepository ledgerRepository;

    @DynamicPropertySource
    static void registerDatabaseProperties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", () -> JDBC_URL);
        registry.add("spring.datasource.username", () -> DATABASE_USERNAME);
        registry.add("spring.datasource.password", () -> DATABASE_PASSWORD);
        registry.add("spring.datasource.driver-class-name", () -> "org.postgresql.Driver");
        registry.add("spring.jpa.hibernate.ddl-auto", () -> "create-drop");
    }

    @Test
    void pessimisticWriteLockPreventsOversellingOnPostgreSql() throws InterruptedException {
        productInventoryService.createProductInventory(SKU, "PostgreSQL Lock Product", 5);

        int attempts = 10;
        CountDownLatch readyLatch = new CountDownLatch(attempts);
        CountDownLatch startLatch = new CountDownLatch(1);
        AtomicInteger successfulOrders = new AtomicInteger();
        AtomicReference<Throwable> unexpectedFailure = new AtomicReference<>();
        var executor = Executors.newFixedThreadPool(attempts);

        for (int i = 0; i < attempts; i++) {
            executor.submit(() -> {
                readyLatch.countDown();
                try {
                    if (!startLatch.await(5, TimeUnit.SECONDS)) {
                        throw new IllegalStateException("Concurrency test did not start all workers");
                    }
                    orderService.createOrder(SKU, 1);
                    successfulOrders.incrementAndGet();
                } catch (BusinessException expected) {
                    // The remaining requests must be rejected after stock is frozen.
                } catch (InterruptedException exception) {
                    Thread.currentThread().interrupt();
                    unexpectedFailure.compareAndSet(null, exception);
                } catch (Throwable exception) {
                    unexpectedFailure.compareAndSet(null, exception);
                }
            });
        }

        assertThat(readyLatch.await(5, TimeUnit.SECONDS)).isTrue();
        startLatch.countDown();
        executor.shutdown();
        assertThat(executor.awaitTermination(20, TimeUnit.SECONDS)).isTrue();
        assertThat(unexpectedFailure).hasValue(null);

        ProductInventorySnapshot inventory = productInventoryService.getBySku(SKU);
        assertThat(successfulOrders).hasValue(5);
        assertThat(inventory.availableQuantity()).isZero();
        assertThat(inventory.frozenQuantity()).isEqualTo(5);
        assertThat(ledgerRepository.findBySku(SKU)).hasSize(5);
    }
}
