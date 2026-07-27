package com.turyn.inventoryflow.resilience;

import java.time.Duration;
import java.util.Objects;

public record ResiliencePolicy(
        String dependencyName,
        int maxAttempts,
        Duration callTimeout,
        Duration retryDelay,
        int failureThreshold,
        Duration openDuration) {

    public ResiliencePolicy {
        if (dependencyName == null || dependencyName.isBlank()) {
            throw new IllegalArgumentException("Dependency name must not be blank.");
        }
        if (maxAttempts < 1) {
            throw new IllegalArgumentException("Max attempts must be positive.");
        }
        if (failureThreshold < 1) {
            throw new IllegalArgumentException("Failure threshold must be positive.");
        }
        if (callTimeout == null || callTimeout.isNegative() || callTimeout.isZero()) {
            throw new IllegalArgumentException("Call timeout must be positive.");
        }
        if (retryDelay == null || retryDelay.isNegative()) {
            throw new IllegalArgumentException("Retry delay must not be negative.");
        }
        if (openDuration == null || openDuration.isNegative() || openDuration.isZero()) {
            throw new IllegalArgumentException("Open duration must be positive.");
        }
        Objects.requireNonNull(dependencyName);
    }
}
