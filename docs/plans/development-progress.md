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
  fixes through `TurInv-012`, and product/inventory foundation through
  `TurInv-015`, and order stock reservation through `TurInv-016`.

## Active Feature Set

The user confirmed splitting the project foundation into separate feature
branches:

| Task | Feature | Status |
| --- | --- | --- |
| `TurInv-015` | `product-inventory-foundation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-016` | `order-stock-reservation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-017` | `payment-idempotent-deduction` | implementation in progress on work branch |
| `TurInv-018` | `order-cancellation-ledger` | planned, waits for TurInv-016 base |

## Current Active Feature

- Task number: `TurInv-017`
- Feature branch: `feature/TurInv-017-payment-idempotent-deduction`
- Active work branch: `work/TurInv-017-payment-idempotent-deduction`
- Scope: payment confirmation, idempotent payment identifier handling,
  `CREATED -> PAID`, frozen stock deduction, and `DEDUCT` ledger event.
- Status: implemented locally; full verification, commit, push, and MR flow are next.

## Current Work Summary

- `PaymentService` is implemented on top of the TurInv-016 order and frozen
  inventory model.
- Payment confirmation uses a stable payment identifier as the idempotency key.
- Repeated callbacks must not repeat order state changes, frozen stock
  deduction, or ledger writes.
- Concurrent repeated callbacks with the same payment id are covered by a
  service-level concurrency test.
- The system direction is high-concurrency and high-availability oriented; do
  not use multi-feature parallel development when features depend on shared
  inventory, order, payment, ledger, schema, or API contracts.

## Open Items

- Finish TurInv-017 full hooks, commit, push, and MR flow.
- After TurInv-017 enters `release/0.1.0`, update TurInv-018 from the latest
  release/feature base.
- Use multi-agent parallel development inside a feature when slices are
  independent; use serial feature development when feature dependencies exist.

## Latest Verification Snapshot

- `app\mvnw.cmd -Dtest=OrderServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`: 2 tests passed.
- `app\mvnw.cmd test`: 14 tests passed.
- `app\mvnw.cmd -Dtest=PaymentServiceTests test`: 4 tests passed.
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`: 1 test passed.

## Handoff Notes

- Continue on `work/TurInv-017-payment-idempotent-deduction` until TurInv-017
  is merged.
- Do not start TurInv-018 implementation from a stale release branch; update it
  after TurInv-017 is merged.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
