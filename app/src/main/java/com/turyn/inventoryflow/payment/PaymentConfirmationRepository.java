package com.turyn.inventoryflow.payment;

import org.springframework.data.jpa.repository.JpaRepository;

import java.util.Optional;

public interface PaymentConfirmationRepository extends JpaRepository<PaymentConfirmation, Long> {

    Optional<PaymentConfirmation> findByPaymentId(String paymentId);
}
