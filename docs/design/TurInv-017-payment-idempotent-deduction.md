# TurInv-017 Payment Idempotent Deduction

## Goal

Confirm payment callbacks safely under repeated and concurrent notifications.
Frozen inventory must be deducted exactly once for each paid order.

## Scope

- Accept `orderId` and `paymentId` for payment confirmation.
- Transition orders from `CREATED` to `PAID`.
- Deduct frozen inventory exactly once.
- Persist a unique payment confirmation record keyed by `paymentId`.
- Write one `DEDUCT` ledger record for the business effect.
- Return a stable paid result for repeated callbacks with the same payment id.

## Out Of Scope

- External payment provider integration.
- Refunds, payment reversal, and partial payment.
- Cancellation after payment.

## Design

`PaymentService` checks the payment idempotency record first. If it already
exists, the service returns the previously paid order result without changing
inventory or ledger state.

For new payment ids, the service locks the target order with pessimistic write
mode, rechecks the payment id, locks the inventory row, applies
`CREATED -> PAID`, deducts frozen stock, writes a `PaymentConfirmation`, and
writes a `DEDUCT` ledger event in the same transaction.

## High-Concurrency Note

Concurrent duplicate callbacks for the same order and payment id are serialized
by the order lock. A concurrency test verifies repeated callbacks all return
success while frozen inventory and `DEDUCT` ledger are changed once.

## Acceptance Criteria

- First payment confirmation returns a `PAID` order.
- Frozen inventory decreases by the order quantity.
- Ledger contains `FREEZE` then `DEDUCT` for the order.
- Repeated callbacks with the same payment id are idempotent.
- Concurrent repeated callbacks with the same payment id deduct once.
- A different payment id for an already paid order fails explicitly.
