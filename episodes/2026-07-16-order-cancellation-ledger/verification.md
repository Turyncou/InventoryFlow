# Verification

## Passing

- `app\mvnw.cmd -Dtest=OrderCancellationServiceTests test`
  - 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderCancellationControllerTests test`
  - 1 test passed.
- `app\mvnw.cmd test`
  - 23 tests passed.
- `harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Passed.
- `harness\hooks\inventoryflow-checks.ps1 -Mode security`
  - Passed.
- `harness\hooks\inventoryflow-checks.ps1 -Mode functional`
  - Passed and reran the full 23-test Maven suite.

## Evidence

Tests verify `FREEZE -> RELEASE` ledger sequence for successful cancellation
and `FREEZE -> DEDUCT` remains unchanged when cancelling a paid order fails.
