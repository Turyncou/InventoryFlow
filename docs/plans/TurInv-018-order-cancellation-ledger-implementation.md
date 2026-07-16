# TurInv-018 Implementation Plan

## Steps

1. Add service tests for successful cancellation, paid-order rejection, and
   repeated cancellation rejection.
2. Add API test for cancellation.
3. Add inventory release behavior and `RELEASE` ledger event.
4. Add `InventoryOrder.cancel` and `OrderService.cancelOrder`.
5. Verify with targeted tests, full Maven tests, and project hooks.

## Verification

- `app\mvnw.cmd -Dtest=OrderCancellationServiceTests test`
- `app\mvnw.cmd -Dtest=OrderCancellationControllerTests test`
- `app\mvnw.cmd test`
- `harness\hooks\inventoryflow-checks.ps1 -Mode functional`
