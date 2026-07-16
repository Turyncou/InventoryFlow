# Self-Learning

## Signal

Cancellation depends on both prior feature outcomes: frozen inventory from
TurInv-016 and paid-state protection from TurInv-017.

## Learning

This feature confirms the dependency rule: features that share order state,
inventory balances, and ledger semantics should be developed serially from the
latest release baseline. Parallel feature work would have risked stale state
machine assumptions.

## Durable Rule

When a new feature changes or consumes the same state machine and ledger model
as another active feature, merge the prerequisite feature to release before
starting implementation.
