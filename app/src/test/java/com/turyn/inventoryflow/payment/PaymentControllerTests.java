package com.turyn.inventoryflow.payment;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.turyn.inventoryflow.order.OrderService;
import com.turyn.inventoryflow.order.OrderSnapshot;
import com.turyn.inventoryflow.product.ProductInventoryService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.security.test.context.support.WithMockUser;

import static org.hamcrest.Matchers.is;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@Transactional
@WithMockUser(roles = "OPERATOR")
class PaymentControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Test
    void confirmsPaymentThroughApi() throws Exception {
        productInventoryService.createProductInventory("SKU-PAY-API-1001", "Payment API Product", 5);
        OrderSnapshot order = orderService.createOrder("SKU-PAY-API-1001", 2);

        mockMvc.perform(post("/api/payments/confirm")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(
                                new ConfirmPaymentRequest(order.id(), "PAY-API-1001")
                        )))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id", is(order.id().intValue())))
                .andExpect(jsonPath("$.status", is("PAID")));
    }
}
