package com.turyn.inventoryflow.order;

import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Lock;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.Optional;

public interface InventoryOrderRepository extends JpaRepository<InventoryOrder, Long> {

    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("select inventoryOrder from InventoryOrder inventoryOrder where inventoryOrder.id = :id")
    Optional<InventoryOrder> findByIdForUpdate(@Param("id") Long id);
}
