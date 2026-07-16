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
  workflow, requirement-start skill, MR/branch gates, requirement-start script
  fixes through `TurInv-012`, product/inventory foundation through
  `TurInv-015`, order stock reservation through `TurInv-016`, and payment
  idempotent deduction through `TurInv-017`.

## Active Feature Set

The user confirmed splitting the project foundation into separate feature
branches:

| Task | Feature | Status |
| --- | --- | --- |
| `TurInv-015` | `product-inventory-foundation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-016` | `order-stock-reservation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-017` | `payment-idempotent-deduction` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-018` | `order-cancellation-ledger` | implemented locally on work branch; full verification pending |

## Current Active Feature

- Task number: `TurInv-018`
- Feature branch: `feature/TurInv-018-order-cancellation-ledger`
- Active work branch: `work/TurInv-018-order-cancellation-ledger`
- Scope: order cancellation, `CREATED -> CANCELLED`, frozen stock release,
  `RELEASE` ledger event, and paid/cancelled order rejection.
- Status: implemented locally; full verification, commit, push, and MR flow are next.

## Current Work Summary

- `OrderService.cancelOrder` releases frozen inventory for `CREATED` orders and
  writes `RELEASE` ledger records.
- `PAID` and already `CANCELLED` orders fail cancellation explicitly.
- The system direction is high-concurrency and high-availability oriented; do
  not use multi-feature parallel development when features depend on shared
  inventory, order, payment, ledger, schema, or API contracts.

## Open Items

- Finish TurInv-018 full hooks, commit, push, and MR flow.
- Use multi-agent parallel development inside a feature when slices are
  independent; use serial feature development when feature dependencies exist.

## Latest Verification Snapshot

- `app\mvnw.cmd -Dtest=OrderServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`: 2 tests passed.
- `app\mvnw.cmd test`: 14 tests passed.
- `app\mvnw.cmd -Dtest=PaymentServiceTests test`: 4 tests passed.
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`: 1 test passed.
- `app\mvnw.cmd -Dtest=OrderCancellationServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderCancellationControllerTests test`: 1 test passed.

## Handoff Notes

- Continue on `work/TurInv-018-order-cancellation-ledger` until TurInv-018 is
  merged.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
