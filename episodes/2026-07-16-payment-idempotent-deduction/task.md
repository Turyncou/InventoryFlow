# Task

Implement TurInv-017 payment idempotent deduction.

## Requirement

Payment callbacks confirm a `CREATED` order, move it to `PAID`, deduct frozen
inventory exactly once, and write a deduction ledger record. Repeated callbacks
with the same payment identifier must be idempotent.

## Branch

- Feature: `feature/TurInv-017-payment-idempotent-deduction`
- Work: `work/TurInv-017-payment-idempotent-deduction`
