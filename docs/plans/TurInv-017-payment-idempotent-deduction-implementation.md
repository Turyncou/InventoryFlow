# TurInv-017 Implementation Plan

## Steps

1. Add payment service tests for first confirmation, repeated idempotent
   callback, concurrent repeated callback, and different payment id rejection.
2. Add API test for payment confirmation.
3. Add payment confirmation persistence keyed by `paymentId`.
4. Add order paid transition and frozen inventory deduction behavior.
5. Implement `PaymentService` and `PaymentController`.
6. Verify with targeted tests, full Maven tests, and project hooks.

## Verification

- `app\mvnw.cmd -Dtest=PaymentServiceTests test`
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`
- `app\mvnw.cmd test`
- `harness\hooks\inventoryflow-checks.ps1 -Mode functional`
