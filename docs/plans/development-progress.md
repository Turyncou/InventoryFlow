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
  `TurInv-015`.

## Active Feature Set

The user confirmed splitting the project foundation into separate feature
branches:

| Task | Feature | Status |
| --- | --- | --- |
| `TurInv-015` | `product-inventory-foundation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-016` | `order-stock-reservation` | implemented locally on work branch; final hooks/MR pending |
| `TurInv-017` | `payment-idempotent-deduction` | planned, waits for TurInv-016 base |
| `TurInv-018` | `order-cancellation-ledger` | planned, waits for TurInv-016 base |

## Current Active Feature

- Task number: `TurInv-016`
- Feature branch: `feature/TurInv-016-order-stock-reservation`
- Active work branch: `work/TurInv-016-order-stock-reservation`
- Scope: order creation, pessimistic inventory freezing, `CREATED` order state,
  freeze ledger record, insufficient stock rejection, concurrent oversell test.
- Status: implemented locally; final hooks, commit, push, and MR flow are next.

## Current Work Summary

- `OrderService` creates orders in `CREATED` status and freezes inventory in
  one transaction.
- Inventory reservation uses pessimistic write locking after the conditional
  JPQL update approach failed the H2 concurrency proof.
- `InventoryLedger` records `FREEZE` events with available/frozen deltas.
- `POST /api/orders` creates an order or returns a 400 business error.

## Open Items

- Finish TurInv-016 hooks, commit, push, and MR flow.
- After TurInv-016 enters `release/0.1.0`, update TurInv-017 and TurInv-018
  branches from the latest release/feature base.
- Use multi-agent parallel development only for independent slices after shared
  order/inventory contracts are stable.

## Latest Verification Snapshot

- `app\mvnw.cmd -Dtest=OrderServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`: 2 tests passed.
- `app\mvnw.cmd test`: 14 tests passed.

## Handoff Notes

- Continue on `work/TurInv-016-order-stock-reservation` until TurInv-016 is
  merged.
- Do not start TurInv-017/018 implementation from stale release branches;
  update them after TurInv-016 is merged.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
