package com.turyn.inventoryflow.order;

import com.fasterxml.jackson.databind.ObjectMapper;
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
class OrderControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private ProductInventoryService productInventoryService;

    @Test
    void createsOrderThroughApi() throws Exception {
        productInventoryService.createProductInventory("SKU-ORDER-API-1001", "API Product", 6);

        mockMvc.perform(post("/api/orders")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(new CreateOrderRequest("SKU-ORDER-API-1001", 2))))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.sku", is("SKU-ORDER-API-1001")))
                .andExpect(jsonPath("$.quantity", is(2)))
                .andExpect(jsonPath("$.status", is("CREATED")));
    }

    @Test
    void rejectsOrderWhenInventoryIsInsufficientThroughApi() throws Exception {
        productInventoryService.createProductInventory("SKU-ORDER-API-1002", "Small API Product", 1);

        mockMvc.perform(post("/api/orders")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(new CreateOrderRequest("SKU-ORDER-API-1002", 2))))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.message", is("Insufficient available inventory")));
    }
}
