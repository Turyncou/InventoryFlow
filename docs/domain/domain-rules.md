# InventoryFlow Domain Rules

InventoryFlow models inventory reservation and order payment consistency for a
realistic inventory-order lifecycle.

## Business Direction

InventoryFlow manages product inventory, order creation, payment confirmation,
order cancellation, and inventory ledger tracking. The system exists to prevent
inventory oversell, duplicate deduction, inconsistent order states, and repeated
payment callback effects.

Inventory ledger records are required business evidence. They must explain each
inventory freeze, deduction, and release so the system can support
troubleshooting, audit, reconciliation, and data recovery.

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

