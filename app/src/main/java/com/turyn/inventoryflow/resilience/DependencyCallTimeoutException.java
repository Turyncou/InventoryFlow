package com.turyn.inventoryflow.resilience;

public class DependencyCallTimeoutException extends RuntimeException {

    public DependencyCallTimeoutException(String dependencyName) {
        super("Dependency call timed out: " + dependencyName);
    }
}
