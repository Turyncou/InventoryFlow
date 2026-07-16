# Minimum Runnable Framework Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a minimal runnable Spring Boot backend scaffold for InventoryFlow.

**Architecture:** Create a Maven project under `app/` with one Spring Boot
application class, a health endpoint, package boundary placeholders, and tests.
Use a local PowerShell Maven runner and `app/mvnw.cmd` so the project can build
without a globally installed Maven.

**Tech Stack:** Java 17 source compatibility, Spring Boot, Maven, JUnit 5,
Spring Boot Test.

**Execution Model:** Default to multi-agent development. The coordinator splits
independent tasks across specialized agents for implementation, tests, review,
and acceptance, then integrates their results. Keep serial execution for tasks
that modify the same files or have unavoidable ordering constraints.

---

### Task 1: Build Tooling

**Files:**
- Create: `app/pom.xml`
- Create: `app/mvnw.ps1`
- Create: `app/mvnw.cmd`
- Modify: `.gitignore`

- [ ] Add Maven project metadata and dependencies.
- [ ] Add PowerShell Maven runner that downloads Maven into `.mvn-cache/`.
- [ ] Ignore IDE, local agent state, Maven cache, and build output.

### Task 2: Tests First

**Files:**
- Create: `app/src/test/java/com/turyn/inventoryflow/InventoryFlowApplicationTests.java`
- Create: `app/src/test/java/com/turyn/inventoryflow/health/HealthEndpointTests.java`
- Create: `app/src/test/java/com/turyn/inventoryflow/architecture/PackageStructureTests.java`

- [ ] Write a Spring context test.
- [ ] Write a MockMvc health endpoint test expecting `{"status":"UP","service":"InventoryFlow"}`.
- [ ] Write a package structure test for product, inventory, order, payment, and ledger.
- [ ] Run `app\mvnw.cmd test` and confirm failure because implementation is missing.

### Task 3: Minimal Implementation

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/InventoryFlowApplication.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/health/HealthController.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/health/HealthResponse.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/{product,inventory,order,payment,ledger}/package-info.java`
- Create: `app/src/main/resources/application.yml`

- [ ] Add the Spring Boot application entry point.
- [ ] Add `GET /api/health`.
- [ ] Add package boundary documentation files.
- [ ] Add application name configuration.
- [ ] Run tests and confirm pass.

### Task 4: Documentation And Verification

**Files:**
- Modify: `docs/plans/requirements/TurInv-013-minimum-runnable-framework.md`
- Modify: `docs/plans/development-progress.md` when available on this branch.

- [ ] Update requirement plan with selected branches, acceptance criteria, and verification result.
- [ ] Run syntax, security, and build verification.
