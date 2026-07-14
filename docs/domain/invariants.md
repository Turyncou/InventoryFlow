# InventoryFlow Business Invariants

These are the non-negotiable business constraints for InventoryFlow.

1. `available_stock >= 0`
2. `frozen_stock >= 0`
3. Paid order quantity must never exceed initialized inventory.
4. Creating an order must atomically freeze inventory.
5. Cancelling an unpaid order must release frozen inventory exactly once.
6. Confirming payment must deduct frozen inventory exactly once.
7. The same payment callback must be idempotent.
8. Illegal order status transitions must fail explicitly.
9. Every inventory change must create an inventory ledger record.
10. Inventory ledger records must be sufficient to explain current available and frozen stock.

If a requested change violates these invariants, stop and make the conflict explicit before implementing.

