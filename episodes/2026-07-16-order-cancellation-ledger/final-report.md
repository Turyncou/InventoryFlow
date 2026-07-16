# Final Report

TurInv-018 adds cancellation of unpaid orders and release ledger tracking.

## Result

- `POST /api/orders/{orderId}/cancel` cancels `CREATED` orders.
- Frozen inventory returns to available inventory.
- Successful cancellation writes a `RELEASE` ledger event.
- `PAID` and already `CANCELLED` orders are not cancellable.

## Verification

- `app\mvnw.cmd -Dtest=OrderCancellationServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderCancellationControllerTests test`: 1 test passed.
