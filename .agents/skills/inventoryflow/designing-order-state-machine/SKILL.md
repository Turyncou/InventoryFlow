---
name: designing-order-state-machine
description: Use when changing order states, transitions, payment, cancellation, or tests involving legal and illegal order status changes.
---

# Designing Order State Machine

Read `docs/domain/state-machine.md` before changing order behavior.

## Required Properties

- `CREATED -> PAID` is legal.
- `CREATED -> CANCELLED` is legal.
- `CANCELLED -> PAID` is illegal.
- `PAID -> CANCELLED` is illegal in the MVP.
- Illegal transitions must not change inventory.

## Tests

Add tests for both legal and illegal transitions whenever state behavior changes.

