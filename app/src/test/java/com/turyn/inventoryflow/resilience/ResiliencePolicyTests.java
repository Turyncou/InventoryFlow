package com.turyn.inventoryflow.resilience;

import org.junit.jupiter.api.Test;

import java.time.Duration;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;

class ResiliencePolicyTests {

    @Test
    void acceptsPositiveLimitsAndNonNegativeDelays() {
        assertDoesNotThrow(() -> new ResiliencePolicy(
                "payment-provider", 3, Duration.ofSeconds(1), Duration.ZERO, 2, Duration.ofSeconds(5)));
    }

    @Test
    void rejectsBlankDependencyName() {
        assertThrows(IllegalArgumentException.class, () -> new ResiliencePolicy(
                " ", 3, Duration.ofSeconds(1), Duration.ZERO, 2, Duration.ofSeconds(5)));
    }

    @Test
    void rejectsNonPositiveAttemptsAndThresholds() {
        assertThrows(IllegalArgumentException.class, () -> new ResiliencePolicy(
                "payment-provider", 0, Duration.ofSeconds(1), Duration.ZERO, 2, Duration.ofSeconds(5)));
        assertThrows(IllegalArgumentException.class, () -> new ResiliencePolicy(
                "payment-provider", 3, Duration.ofSeconds(1), Duration.ZERO, 0, Duration.ofSeconds(5)));
    }

    @Test
    void rejectsNegativeDelays() {
        assertThrows(IllegalArgumentException.class, () -> new ResiliencePolicy(
                "payment-provider", 3, Duration.ofSeconds(1), Duration.ofMillis(-1), 2, Duration.ofSeconds(5)));
    }

    @Test
    void rejectsNonPositiveCallTimeout() {
        assertThrows(IllegalArgumentException.class, () -> new ResiliencePolicy(
                "payment-provider", 3, Duration.ZERO, Duration.ZERO, 2, Duration.ofSeconds(5)));
    }
}
