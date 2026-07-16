# TurInv-018 Order Cancellation Ledger

## Goal

Cancel unpaid orders safely and release frozen inventory exactly once.

## Scope

- Allow `CREATED -> CANCELLED`.
- Reject cancelling `PAID` or already `CANCELLED` orders.
- Release frozen inventory back to available inventory in the same transaction.
- Write one `RELEASE` ledger record for every successful cancellation.
- Expose an order cancellation API.

## Out Of Scope

- Refunds and paid-order reversal.
- Expiration jobs and automatic timeout cancellation.
- User permissions and authentication.

## Design

`OrderService.cancelOrder` locks the order row, locks the inventory row, applies
the state transition through `InventoryOrder.cancel`, calls
`Inventory.releaseFrozen`, and writes a `RELEASE` ledger event in one
transaction.

The same state-machine rule protects idempotency of inventory release:
successful cancellation changes the order to `CANCELLED`, and a second
cancellation fails before inventory or ledger changes.

## Acceptance Criteria

- A `CREATED` order can be cancelled.
- Available stock increases and frozen stock decreases by the order quantity.
- Ledger contains `FREEZE` then `RELEASE`.
- Cancelling a `PAID` order fails explicitly and preserves inventory.
- Cancelling an already cancelled order fails without duplicate release.
- `POST /api/orders/{orderId}/cancel` returns a cancelled order.
