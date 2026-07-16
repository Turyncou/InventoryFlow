package com.turyn.inventoryflow.payment;

import com.turyn.inventoryflow.order.OrderSnapshot;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/payments")
public class PaymentController {

    private final PaymentService paymentService;

    public PaymentController(PaymentService paymentService) {
        this.paymentService = paymentService;
    }

    @PostMapping("/confirm")
    public OrderSnapshot confirmPayment(@RequestBody ConfirmPaymentRequest request) {
        return paymentService.confirmPayment(request.orderId(), request.paymentId());
    }
}
