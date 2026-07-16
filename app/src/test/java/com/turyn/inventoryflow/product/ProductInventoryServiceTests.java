package com.turyn.inventoryflow.product;

import com.turyn.inventoryflow.common.BusinessException;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@SpringBootTest
@Transactional
class ProductInventoryServiceTests {

    @Autowired
    private ProductInventoryService productInventoryService;

    @Test
    void createsProductInventoryWithAvailableStockAndNoFrozenStock() {
        ProductInventorySnapshot snapshot = productInventoryService.createProductInventory(
                "SKU-1001",
                "Test Product",
                50
        );

        assertThat(snapshot.sku()).isEqualTo("SKU-1001");
        assertThat(snapshot.name()).isEqualTo("Test Product");
        assertThat(snapshot.availableQuantity()).isEqualTo(50);
        assertThat(snapshot.frozenQuantity()).isZero();

        ProductInventorySnapshot loaded = productInventoryService.getBySku("SKU-1001");
        assertThat(loaded.availableQuantity()).isEqualTo(50);
        assertThat(loaded.frozenQuantity()).isZero();
    }

    @Test
    void rejectsDuplicateSku() {
        productInventoryService.createProductInventory("SKU-1002", "First", 10);

        assertThatThrownBy(() -> productInventoryService.createProductInventory("SKU-1002", "Second", 20))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("SKU already exists");
    }

    @Test
    void rejectsNegativeInitialQuantity() {
        assertThatThrownBy(() -> productInventoryService.createProductInventory("SKU-1003", "Invalid", -1))
                .isInstanceOf(BusinessException.class)
                .hasMessageContaining("Initial quantity must not be negative");
    }
}
