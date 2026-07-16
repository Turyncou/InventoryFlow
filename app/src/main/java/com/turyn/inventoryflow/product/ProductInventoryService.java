package com.turyn.inventoryflow.product;

import com.turyn.inventoryflow.common.BusinessException;
import com.turyn.inventoryflow.inventory.Inventory;
import com.turyn.inventoryflow.inventory.InventoryRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class ProductInventoryService {

    private final ProductRepository productRepository;
    private final InventoryRepository inventoryRepository;

    public ProductInventoryService(
            ProductRepository productRepository,
            InventoryRepository inventoryRepository
    ) {
        this.productRepository = productRepository;
        this.inventoryRepository = inventoryRepository;
    }

    @Transactional
    public ProductInventorySnapshot createProductInventory(String sku, String name, long initialQuantity) {
        validateText(sku, "SKU is required");
        validateText(name, "Product name is required");
        if (initialQuantity < 0) {
            throw new BusinessException("Initial quantity must not be negative");
        }
        if (productRepository.existsBySku(sku)) {
            throw new BusinessException("SKU already exists: " + sku);
        }

        Product product = productRepository.save(new Product(sku, name));
        Inventory inventory = inventoryRepository.save(new Inventory(product, initialQuantity));
        return toSnapshot(inventory);
    }

    @Transactional(readOnly = true)
    public ProductInventorySnapshot getBySku(String sku) {
        validateText(sku, "SKU is required");
        Inventory inventory = inventoryRepository.findByProductSku(sku)
                .orElseThrow(() -> new BusinessException("Product inventory not found: " + sku));
        return toSnapshot(inventory);
    }

    private ProductInventorySnapshot toSnapshot(Inventory inventory) {
        Product product = inventory.getProduct();
        return new ProductInventorySnapshot(
                product.getSku(),
                product.getName(),
                inventory.getAvailableQuantity(),
                inventory.getFrozenQuantity()
        );
    }

    private void validateText(String value, String message) {
        if (value == null || value.isBlank()) {
            throw new BusinessException(message);
        }
    }
}
