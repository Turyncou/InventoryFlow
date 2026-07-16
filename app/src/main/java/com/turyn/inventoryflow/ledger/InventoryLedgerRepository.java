package com.turyn.inventoryflow.ledger;

import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface InventoryLedgerRepository extends JpaRepository<InventoryLedger, Long> {

    List<InventoryLedger> findByOrderId(Long orderId);

    List<InventoryLedger> findBySku(String sku);
}
