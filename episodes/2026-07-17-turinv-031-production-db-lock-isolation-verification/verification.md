# Verification

- `\.\mvnw.cmd test`: passed, 23 tests, exit code 0. The production-db tag is
  intentionally excluded from the default suite.
- The repository-owned `inventoryflow-postgres-test` container was created
  from `postgres:16-alpine`, reported healthy, and exposed only on port 55432.
- `powershell -File harness/testing/run-production-db-test.ps1`: passed, 1
  production database test, exit code 0, PostgreSQL 16.14.
- Production result: 10 concurrent attempts, 5 successful orders, zero
  available stock, 5 frozen units, 5 freeze ledger rows.
- An earlier run against another project's container was rejected and is not
  part of this evidence.
- Docker Desktop's Testcontainers named-pipe auto-discovery remains
  environment-sensitive; the project runner uses the owned container contract
  explicitly and produces no cross-project fallback.
- `git diff --check`: passed.
- Load, soak, spike, and fault testing: deferred; this feature establishes the
  database correctness prerequisite.
