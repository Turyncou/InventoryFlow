package com.turyn.inventoryflow.resilience;

import java.time.Instant;

public record ResilienceSnapshot(
        String dependencyName,
        CircuitState state,
        int totalAttempts,
        int consecutiveFailures,
        Instant nextProbeAt) {
}
