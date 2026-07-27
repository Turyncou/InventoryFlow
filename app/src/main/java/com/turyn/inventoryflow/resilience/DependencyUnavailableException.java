package com.turyn.inventoryflow.resilience;

public class DependencyUnavailableException extends RuntimeException {

    public DependencyUnavailableException(String dependencyName) {
        super("Dependency is unavailable: " + dependencyName);
    }
}
