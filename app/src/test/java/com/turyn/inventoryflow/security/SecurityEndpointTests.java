package com.turyn.inventoryflow.security;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.transaction.annotation.Transactional;

import java.nio.charset.StandardCharsets;
import java.util.Base64;
import java.util.Map;

import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@SpringBootTest(properties = {
        "inventoryflow.security.operator.username=operator",
        "inventoryflow.security.operator.password=operator-password",
        "inventoryflow.security.readonly.username=readonly",
        "inventoryflow.security.readonly.password=readonly-password"
})
@AutoConfigureMockMvc
@Transactional
class SecurityEndpointTests {

    @Autowired
    private MockMvc mockMvc;

    @Autowired
    private ObjectMapper objectMapper;

    @Test
    void healthEndpointRemainsPublic() throws Exception {
        mockMvc.perform(get("/api/health"))
                .andExpect(status().isOk());
    }

    @Test
    void protectedBusinessEndpointRejectsAnonymousRequest() throws Exception {
        mockMvc.perform(get("/api/products/UNKNOWN/inventory"))
                .andExpect(status().isUnauthorized());
    }

    @Test
    void readonlyRoleCanReadButCannotMutate() throws Exception {
        mockMvc.perform(post("/api/products")
                        .with(basicAuth("operator", "operator-password"))
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "sku", "SKU-SECURITY-1",
                                "name", "Security Product",
                                "initialQuantity", 5
                        ))))
                .andExpect(status().isCreated());

        mockMvc.perform(get("/api/products/SKU-SECURITY-1/inventory")
                        .with(basicAuth("readonly", "readonly-password")))
                .andExpect(status().isOk());

        mockMvc.perform(post("/api/products")
                        .with(basicAuth("readonly", "readonly-password"))
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(objectMapper.writeValueAsString(Map.of(
                                "sku", "SKU-SECURITY-2",
                                "name", "Blocked Product",
                                "initialQuantity", 5
                        ))))
                .andExpect(status().isForbidden());
    }

    private static org.springframework.test.web.servlet.request.RequestPostProcessor basicAuth(
            String username,
            String password) {
        String encoded = Base64.getEncoder().encodeToString(
                (username + ":" + password).getBytes(StandardCharsets.UTF_8)
        );
        return request -> {
            request.addHeader("Authorization", "Basic " + encoded);
            return request;
        };
    }
}
