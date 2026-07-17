# TurInv-031 Production Database Lock And Isolation Verification

## Decision

Add a test-only PostgreSQL Testcontainers integration test. The application
continues to use H2 for fast unit/integration tests; this feature adds a real
database gate for the pessimistic row-lock behavior already declared by
`InventoryRepository` and `InventoryOrderRepository`.

## Test Boundary

The test starts PostgreSQL through Docker, injects its JDBC properties with
Spring's dynamic test property mechanism, creates one inventory record, and
executes concurrent order attempts through the real `OrderService` transaction
boundary. It asserts business state and ledger evidence after all workers end.

## Verification Contract

For 5 available units and 10 one-unit attempts:

- exactly 5 orders succeed;
- available quantity is 0;
- frozen quantity is 5;
- exactly 5 freeze ledger records exist.

Docker/Testcontainers availability is an environment prerequisite. A missing
Docker runtime is a blocked verification result, not evidence of success. The
fallback is permitted only for the repository-owned container created by
`harness/testing/start-inventoryflow-postgres.ps1`; another project's database
must never be used.

## External Practice Localized

The implementation follows the local summary in
`docs/references/testcontainers-production-db-reference.md`.

## Commands

- Fast suite: `\.\mvnw.cmd test` excludes the environment-dependent tag.
- Production database gate:
  `powershell -File harness/testing/run-production-db-test.ps1`.

The runner starts the repository-owned container and exports its fixed
connection settings before invoking Maven. This avoids Docker Desktop's
Windows named-pipe auto-discovery mismatch while preserving Testcontainers as
the default path when no explicit project container is configured.

If Testcontainers cannot access the local Docker API, the runner uses the
project-owned container rather than H2 or another project.
