# TurInv-016 Implementation Plan

## Steps

1. Add service and API tests for order creation, stock freezing, ledger records,
   insufficient stock, and concurrency.
2. Add order, ledger, and repository types.
3. Add pessimistic inventory locking and domain freeze behavior.
4. Implement `OrderService` and `OrderController`.
5. Run targeted order tests, full Maven tests, and project hooks.
6. Record the episode and self-learning outcome before MR review.

## Verification

- `app\mvnw.cmd -Dtest=OrderServiceTests test`
- `app\mvnw.cmd -Dtest=OrderControllerTests test`
- `app\mvnw.cmd test`
- `harness\hooks\inventoryflow-checks.ps1 -Mode functional`
