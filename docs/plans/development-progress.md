# Development Progress

This file is the first progress document to read when starting or resuming a
Codex session for InventoryFlow.

Keep it concise and current. It should summarize the latest development state,
not replace episodes, design documents, or Git history.

## Startup Rule

Every new session must read this file after `AGENTS.md` and before planning or
editing.

## Release Baseline

- Current release branch: `release/0.1.0`
- Release includes the minimum runnable Spring Boot framework, startup context
  workflow, requirement-start skill, MR/branch gates, and requirement-start
  script fixes through `TurInv-012`.

## Active Feature Set

The user confirmed splitting the project基础功能 into separate feature branches:

| Task | Feature | Status |
| --- | --- | --- |
| `TurInv-015` | `product-inventory-foundation` | implementation in progress |
| `TurInv-016` | `order-stock-reservation` | planned, waits for TurInv-015 base |
| `TurInv-017` | `payment-idempotent-deduction` | planned, waits for TurInv-015/016 base |
| `TurInv-018` | `order-cancellation-ledger` | planned, waits for TurInv-015/016 base |

## Current Active Feature

- Task number: `TurInv-015`
- Feature branch: `feature/TurInv-015-product-inventory-foundation`
- Active work branch: `work/TurInv-015-product-inventory-foundation`
- Scope: product persistence, inventory persistence, initial stock setup, read
  API, non-negative inventory invariants, duplicate SKU rejection.
- Status: implemented locally; verification and MR flow are next.

## Current Work Summary

- Product and inventory foundation uses Spring Data JPA with H2 for tests.
- `ProductInventoryService` creates product and inventory rows in one
  transaction.
- `POST /api/products` creates product inventory.
- `GET /api/products/{sku}/inventory` reads current inventory state.
- `BusinessException` maps to HTTP 400 through `ApiExceptionHandler`.
- Java hook false positives for constructors and records were corrected in the
  same work because they affected the Java MR gate.

## Open Items

- Finish TurInv-015 verification, self-learning, commit, push, and MR flow.
- After TurInv-015 enters `release/0.1.0`, rebase or recreate TurInv-016,
  TurInv-017, and TurInv-018 work from the updated release/feature base.
- Use multi-agent parallel development only after the shared product/inventory
  model is stable.

## Latest Verification Snapshot

- `app\mvnw.cmd test`: 9 tests passed.
- `inventoryflow-checks.ps1 -Mode syntax`: passed after hook false-positive
  fixes.
- `inventoryflow-checks.ps1 -Mode security`: passed.

## Handoff Notes

- Continue on `work/TurInv-015-product-inventory-foundation` until TurInv-015
  is merged.
- Do not start TurInv-016/017/018 implementation from stale release branches;
  update them after TurInv-015 is merged.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
