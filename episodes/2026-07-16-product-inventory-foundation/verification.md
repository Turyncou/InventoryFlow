# Verification

## RED

- `app\mvnw.cmd -Dtest=ProductInventoryServiceTests test`
  - Result: failed before implementation because JPA dependencies and product
    inventory classes did not exist.
- `app\mvnw.cmd -Dtest=ProductInventoryControllerTests#rejectsDuplicateSkuThroughApi test`
  - Result: failed because `BusinessException` was not mapped to HTTP 400.

## GREEN

- `app\mvnw.cmd -Dtest=ProductInventoryServiceTests test`
  - Exit code: 0
  - Result: 3 tests passed.
- `app\mvnw.cmd -Dtest=ProductInventoryControllerTests test`
  - Exit code: 0
  - Result: 3 tests passed.
- `app\mvnw.cmd test`
  - Exit code: 0
  - Result: 9 tests passed, 0 failures, 0 errors.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: Java syntax/style checks passed for changed Java files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Result: security checks passed.
