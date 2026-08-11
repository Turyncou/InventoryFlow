package com.turyn.inventoryflow.product;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.security.test.context.support.WithMockUser;

import java.util.Map;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest
@AutoConfigureMockMvc
@Transactional
@WithMockUser(roles = "OPERATOR")
class ProductInventoryControllerTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Test
    void createsProductInventoryThroughApi() throws Exception {
        Map<String, Object> request = Map.of(
                "sku", "SKU-API-1",
                "name", "API Product",
                "initialQuantity", 30
        );

        mockMvc.perform(post("/api/products")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(request)))
                .andExpect(status().isCreated())
                .andExpect(jsonPath("$.sku").value("SKU-API-1"))
                .andExpect(jsonPath("$.availableQuantity").value(30))
                .andExpect(jsonPath("$.frozenQuantity").value(0));
    }

    @Test
    void readsProductInventoryBySkuThroughApi() throws Exception {
        Map<String, Object> request = Map.of(
                "sku", "SKU-API-2",
                "name", "Readable Product",
                "initialQuantity", 12
        );

        mockMvc.perform(post("/api/products")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(request)))
                .andExpect(status().isCreated());

        mockMvc.perform(get("/api/products/SKU-API-2/inventory"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.sku").value("SKU-API-2"))
                .andExpect(jsonPath("$.name").value("Readable Product"))
                .andExpect(jsonPath("$.availableQuantity").value(12))
                .andExpect(jsonPath("$.frozenQuantity").value(0));
    }

    @Test
    void rejectsDuplicateSkuThroughApi() throws Exception {
        Map<String, Object> request = Map.of(
                "sku", "SKU-API-3",
                "name", "Duplicate Product",
                "initialQuantity", 8
        );

        mockMvc.perform(post("/api/products")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(request)))
                .andExpect(status().isCreated());

        mockMvc.perform(post("/api/products")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(request)))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.message").value("SKU already exists: SKU-API-3"));
    }
}
