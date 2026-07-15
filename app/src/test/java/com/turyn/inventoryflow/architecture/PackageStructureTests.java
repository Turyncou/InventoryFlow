package com.turyn.inventoryflow.architecture;

import org.junit.jupiter.api.Test;

import java.nio.file.Files;
import java.nio.file.Path;

import static org.assertj.core.api.Assertions.assertThat;

class PackageStructureTests {

    @Test
    void domainBoundaryPackagesExist() {
        Path sourceRoot = Path.of("src", "main", "java", "com", "turyn", "inventoryflow");

        assertThat(Files.isDirectory(sourceRoot.resolve("product"))).isTrue();
        assertThat(Files.isDirectory(sourceRoot.resolve("inventory"))).isTrue();
        assertThat(Files.isDirectory(sourceRoot.resolve("order"))).isTrue();
        assertThat(Files.isDirectory(sourceRoot.resolve("payment"))).isTrue();
        assertThat(Files.isDirectory(sourceRoot.resolve("ledger"))).isTrue();
    }
}
