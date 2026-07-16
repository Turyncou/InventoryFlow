# TurInv-015 Product Inventory Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement persistent product and inventory initialization.

**Architecture:** Add Spring Data JPA and H2. Keep controllers thin, put business validation and transactions in `ProductInventoryService`, and use repositories only for persistence access.

**Tech Stack:** Java 17, Spring Boot 3.5, Spring Web, Spring Data JPA, H2, JUnit 5, MockMvc.

---

### Task 1: Persistence Setup

**Files:**
- Modify: `app/pom.xml`
- Modify: `app/src/main/resources/application.yml`

- [ ] Add Spring Data JPA and H2 dependencies.
- [ ] Configure H2 in-memory datasource and Hibernate schema creation for tests.
- [ ] Run `app\mvnw.cmd test` and confirm existing tests still pass.

### Task 2: Product And Inventory Domain

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/product/Product.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/product/ProductRepository.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/inventory/Inventory.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/inventory/InventoryRepository.java`
- Test: `app/src/test/java/com/turyn/inventoryflow/product/ProductInventoryServiceTests.java`

- [ ] Write failing tests for successful initialization, duplicate SKU rejection, and negative quantity rejection.
- [ ] Implement entities and repositories.
- [ ] Run the focused test and confirm it passes.

### Task 3: Product Inventory Service

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/product/ProductInventoryService.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/product/ProductInventorySnapshot.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/common/BusinessException.java`

- [ ] Implement transactional product inventory initialization.
- [ ] Return immutable snapshots from service methods.
- [ ] Keep validation failures explicit through `BusinessException`.

### Task 4: REST API

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/product/ProductInventoryController.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/product/CreateProductInventoryRequest.java`
- Test: `app/src/test/java/com/turyn/inventoryflow/product/ProductInventoryControllerTests.java`

- [ ] Write failing API tests for create and read by SKU.
- [ ] Implement `POST /api/products` and `GET /api/products/{sku}/inventory`.
- [ ] Run focused API tests and confirm they pass.

### Task 5: Verification

**Files:**
- Update: `docs/plans/development-progress.md`
- Create: `episodes/2026-07-16-product-inventory-foundation/*`

- [ ] Run `app\mvnw.cmd test`.
- [ ] Run `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`.
- [ ] Run `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`.
- [ ] Run `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode functional`.
- [ ] Record verification and self-learning evidence.

