---
name: guarding-inventory-invariants
description: Use when changing inventory, order, payment, ledger, concurrency, or any behavior that can affect InventoryFlow business invariants.
---

# Guarding Inventory Invariants

Read `docs/domain/invariants.md` before changing related behavior.

## Required Checks

- Available stock never goes below zero.
- Frozen stock never goes below zero.
- Paid quantity never exceeds initialized inventory.
- Inventory changes are reflected in ledger records.
- Failed operations do not leave partial business state.

## Testing Focus

Add or update tests for every invariant touched by the change.

