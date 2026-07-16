# TurInv-016 Order Stock Reservation

## Goal

Create orders while atomically freezing inventory so concurrent requests cannot
oversell stock.

## Scope

- Accept SKU and quantity for order creation.
- Create an order in `CREATED` status.
- Freeze available inventory into frozen inventory in the same transaction.
- Write one freeze ledger record for every successful order.
- Reject invalid quantity, unknown SKU, and insufficient stock explicitly.

## Out Of Scope

- Payment confirmation and frozen stock deduction.
- Order cancellation and frozen stock release.
- External user identity, pricing, and fulfillment.

## Design

`OrderService` owns the order creation transaction. It loads the inventory row
with a pessimistic write lock, calls `Inventory.freeze(quantity)`, persists an
`InventoryOrder`, and writes an `InventoryLedger` event of type `FREEZE`.

The locked read is used instead of a JPQL conditional update because the H2
concurrency test showed the conditional update path did not prevent all
concurrent reservations from succeeding. The pessimistic lock gives this MVP a
clear database-backed serialization point.

## Acceptance Criteria

- Successful order creation returns a `CREATED` order.
- Available inventory decreases and frozen inventory increases by the order
  quantity.
- A freeze ledger record explains the stock movement.
- Insufficient stock fails without changing inventory or writing a ledger for
  the failed SKU.
- Concurrent one-unit orders cannot exceed initialized inventory.
- `app\mvnw.cmd test` passes.
