package com.turyn.inventoryflow.order;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/orders")
public class OrderController {

    private final OrderService orderService;

    public OrderController(OrderService orderService) {
        this.orderService = orderService;
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public OrderSnapshot createOrder(@RequestBody CreateOrderRequest request) {
        return orderService.createOrder(request.sku(), request.quantity());
    }

    @PostMapping("/{orderId}/cancel")
    public OrderSnapshot cancelOrder(@PathVariable Long orderId) {
        return orderService.cancelOrder(orderId);
    }
}
