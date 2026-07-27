# Timeout Retry Recovery Contracts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a deterministic, bounded resilience executor for one external dependency without changing current inventory/order transactions.

**Architecture:** A validated immutable policy feeds a thread-safe executor. The executor owns retry attempts and a three-state circuit breaker, while a safe snapshot exposes operational state without exception details.

**Tech Stack:** Java 17, Spring Boot 3 project conventions, JUnit 5, `java.time.Clock`, `java.util.concurrent`.

---

### Task 1: Define the resilience contract

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/resilience/CircuitState.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/resilience/ResiliencePolicy.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/resilience/ResilienceSnapshot.java`
- Create: `app/src/main/java/com/turyn/inventoryflow/resilience/DependencyUnavailableException.java`
- Test: `app/src/test/java/com/turyn/inventoryflow/resilience/ResiliencePolicyTests.java`

- [ ] **Step 1: Write tests for valid and invalid policy values.** Assert that attempts and failure thresholds are positive, delays are non-negative, and the dependency name is nonblank.
- [ ] **Step 2: Run `.\mvnw.cmd '-Dtest=ResiliencePolicyTests' test` and confirm the new types are absent.**
- [ ] **Step 3: Add the enum, validated record, snapshot record, and stable exception.** Keep the exception message generic and exclude upstream cause text from the public contract.
- [ ] **Step 4: Run `.\mvnw.cmd '-Dtest=ResiliencePolicyTests' test` and confirm it passes.**

### Task 2: Implement bounded retry and circuit transitions

**Files:**
- Create: `app/src/main/java/com/turyn/inventoryflow/resilience/ResilienceExecutor.java`
- Test: `app/src/test/java/com/turyn/inventoryflow/resilience/ResilienceExecutorTests.java`

- [ ] **Step 1: Write failing tests for retry success, exhaustion, threshold opening, open fail-fast, half-open success, and half-open failure.** Use `Clock.fixed` or an injected mutable clock and zero retry delay so tests are deterministic.
- [ ] **Step 2: Add a timeout test and a concurrent single-probe test with two callers after cooldown.** Assert that a stalled dependency is cancelled at the call budget and only one half-open dependency invocation occurs while the other caller fails fast.
- [ ] **Step 3: Implement `ResilienceExecutor` with synchronized state transitions, bounded `Callable` attempts, and `Thread.sleep` only when the configured delay is positive.** Never retry `Error` and wrap exhausted failures in `DependencyUnavailableException`.
- [ ] **Step 4: Run `.\mvnw.cmd '-Dtest=ResilienceExecutorTests' test` and confirm all focused tests pass.**

### Task 3: Run project verification and record readiness

**Files:**
- Modify: `docs/plans/requirements/TurInv-036-inventoryflow.md`
- Modify: `docs/plans/development-progress.md`
- Test: `app/src/test/java/com/turyn/inventoryflow/resilience/ResilienceExecutorTests.java`

- [ ] **Step 1: Run `app\mvnw.cmd test` from the repository root and the Java syntax/style hook.**
- [ ] **Step 2: Run the local load smoke profile only if the executor is wired into an HTTP endpoint; otherwise record it as not applicable.**
- [ ] **Step 3: Update the requirement plan with exact results and remaining integration risk.**
- [ ] **Step 4: Run `git diff --check` and review the changed-file list.**
- [ ] **Step 5: Commit with `TurInv-036 feat "建立超时重试恢复契约"` and the required reason/change/impact body.**
