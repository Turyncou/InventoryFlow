# InventoryFlow Domain Rules

InventoryFlow models inventory reservation and order payment consistency.

## Core Concepts

- Product: an item that can be ordered.
- Inventory: available and frozen quantity for a product.
- Order: a request to buy a product quantity.
- Payment callback: external confirmation that an order has been paid.
- Inventory ledger: append-only record of inventory changes.

## Order Creation

Creating an order must reserve inventory.

Expected behavior:

- Validate product exists.
- Validate requested quantity is positive.
- Freeze inventory atomically.
- Create order in `CREATED` status.
- Write inventory ledger record for the freeze operation.

## Payment Confirmation

Confirming payment moves an order from `CREATED` to `PAID`.

Expected behavior:

- Payment callback must be idempotent.
- Repeated callback with the same payment identifier must not deduct inventory twice.
- Frozen inventory is deducted exactly once.
- Inventory ledger records the deduction.

## Order Cancellation

Cancelling an unpaid order moves an order from `CREATED` to `CANCELLED`.

Expected behavior:

- Release frozen inventory exactly once.
- Write inventory ledger record for the release operation.
- Paid orders cannot be cancelled in the MVP.

