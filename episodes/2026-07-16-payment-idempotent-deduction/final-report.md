# Final Report

TurInv-017 adds idempotent payment confirmation and frozen inventory deduction.

## Result

- `POST /api/payments/confirm` confirms a payment.
- Orders move from `CREATED` to `PAID`.
- Frozen inventory is deducted exactly once.
- Repeated and concurrent repeated callbacks with the same payment id are
  idempotent.
- A different payment id for a paid order fails explicitly.

## Verification

- `app\mvnw.cmd -Dtest=PaymentServiceTests test`: 4 tests passed.
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`: 1 test passed.
