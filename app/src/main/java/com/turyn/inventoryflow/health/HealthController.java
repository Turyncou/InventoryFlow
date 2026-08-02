package com.turyn.inventoryflow.health;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.beans.factory.annotation.Value;

@RestController
@RequestMapping("/api/health")
public class HealthController {

    private final String instance;

    public HealthController(@Value("${instance.id:${HOSTNAME:local}}") String instance) {
        this.instance = instance;
    }

    @GetMapping
    public HealthResponse health() {
        return new HealthResponse("UP", "InventoryFlow", instance);
    }
}
