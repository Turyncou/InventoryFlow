---
name: ensuring-payment-idempotency
description: Use when implementing payment confirmation, payment callbacks, payment identifiers, callback logs, or repeated external notifications.
---

# Ensuring Payment Idempotency

Payment callbacks may be repeated. Repetition must not repeat business effects.

## Required Context

Read:

- `docs/domain/domain-rules.md`
- `docs/domain/invariants.md`
- `docs/domain/state-machine.md`

## Required Properties

- Same payment identifier is processed once.
- Duplicate callback returns a stable result or explicit idempotent response.
- Frozen inventory is deducted exactly once.
- Ledger records are not duplicated for the same payment effect.

## Tests

Test repeated callback with the same payment identifier and verify order, inventory, and ledger state.

