# Final Report

TurInv-016 adds order creation with inventory freezing and freeze ledger
records.

## Result

- `POST /api/orders` creates a `CREATED` order.
- Inventory is frozen in the same transaction.
- Each successful order writes one `FREEZE` ledger record.
- Insufficient stock fails without changing inventory for the failed SKU.
- Concurrent order attempts cannot oversell the initialized stock.

## Verification

- `app\mvnw.cmd -Dtest=OrderServiceTests test`: passed.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`: passed.
- `app\mvnw.cmd test`: 14 tests passed.
