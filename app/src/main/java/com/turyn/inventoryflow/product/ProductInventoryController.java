package com.turyn.inventoryflow.product;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/products")
public class ProductInventoryController {

    private final ProductInventoryService productInventoryService;

    public ProductInventoryController(ProductInventoryService productInventoryService) {
        this.productInventoryService = productInventoryService;
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ProductInventorySnapshot createProductInventory(@RequestBody CreateProductInventoryRequest request) {
        return productInventoryService.createProductInventory(
                request.sku(),
                request.name(),
                request.initialQuantity()
        );
    }

    @GetMapping("/{sku}/inventory")
    public ProductInventorySnapshot getInventory(@PathVariable String sku) {
        return productInventoryService.getBySku(sku);
    }
}
