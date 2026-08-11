package com.turyn.inventoryflow.order;

import com.turyn.inventoryflow.product.ProductInventoryService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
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
class OrderCancellationControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ProductInventoryService productInventoryService;

    @Autowired
    private OrderService orderService;

    @Test
    void cancelsOrderThroughApi() throws Exception {
        productInventoryService.createProductInventory("SKU-CANCEL-API-1001", "Cancel API Product", 4);
        OrderSnapshot order = orderService.createOrder("SKU-CANCEL-API-1001", 2);

        mockMvc.perform(post("/api/orders/{orderId}/cancel", order.id()))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id", is(order.id().intValue())))
                .andExpect(jsonPath("$.status", is("CANCELLED")));
    }
}
