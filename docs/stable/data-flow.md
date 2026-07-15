# Data Flow

This document captures the intended durable data flow for InventoryFlow.

## Order And Inventory Flow

```text
create order
  -> validate requested stock
  -> freeze inventory
  -> create order in pending state
  -> payment confirmation
  -> idempotency check
  -> deduct frozen inventory
  -> write ledger/audit record
  -> mark order paid
```

## Cancellation Flow

```text
cancel pending order
  -> validate legal state transition
  -> release frozen inventory
  -> write ledger/audit record
  -> mark order cancelled
```

## Harness Evidence Flow

```text
task
  -> routed context
  -> role agent work
  -> verification
  -> acceptance
  -> self-learning
  -> MR review
  -> episode evidence when threshold is met
```
