---
name: controlling-inventory-concurrency
description: Use when implementing order creation, stock reservation, inventory updates, concurrent tests, or overselling prevention.
---

# Controlling Inventory Concurrency

Prefer database-backed atomicity for the MVP.

## Required Context

Read:

- `docs/domain/invariants.md`
- `docs/engineering/technical-guidelines.md`
- `docs/engineering/verification.md`

## Preferred Pattern

Use conditional update semantics for reservation:

```sql
UPDATE inventory
SET available = available - :quantity,
    frozen = frozen + :quantity
WHERE product_id = :productId
  AND available >= :quantity
```

Then check affected row count.

## Tests

Include concurrent order creation tests that prove successful reservations do not exceed initialized inventory.

