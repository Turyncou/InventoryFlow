# Verification

## Failed First

- `app\mvnw.cmd -Dtest=PaymentServiceTests test`
  - Concurrent repeated callback test initially failed because the test class
    transaction hid setup data from worker threads.

## Passing

- `app\mvnw.cmd -Dtest=PaymentServiceTests test`
  - 4 tests passed after removing the class-level test transaction.
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`
  - 1 test passed.
- `app\mvnw.cmd test`
  - 19 tests passed.
- `harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Passed after fixing one 120-character line in `PaymentControllerTests`.
- `harness\hooks\inventoryflow-checks.ps1 -Mode functional`
  - Passed and reran the full 19-test Maven suite.

## Evidence

The concurrent callback test starts 8 callbacks with the same order id and
payment id, verifies all return successfully, and verifies inventory and ledger
state changed exactly once.
