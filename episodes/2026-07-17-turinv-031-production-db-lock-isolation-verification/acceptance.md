# Functional Acceptance

## Verdict

`pass`

## Acceptance Criteria

| Given / When / Then | Evidence | Result |
| --- | --- | --- |
| Given Docker is available, when the gate starts, then InventoryFlow uses its own PostgreSQL container | `inventoryflow-postgres-test` created from `postgres:16-alpine`, healthy on port `55432` | pass |
| Given 5 units and 10 concurrent one-unit requests, then exactly 5 succeed | `run-production-db-test.ps1`; `PostgreSqlOrderConcurrencyTests` | pass |
| Then available stock is 0 and frozen stock is 5 | PostgreSQL assertion in the concurrency test | pass |
| Then exactly 5 freeze ledger records exist | PostgreSQL assertion in the concurrency test | pass |
| Existing fast verification remains green | `\.\mvnw.cmd test`; 23 tests passed | pass |
| A missing or incompatible Docker environment must not silently use H2 | fixed project-container runner; no cross-project fallback | pass |

## Risk Notes

- This feature proves database-specific locking and ledger consistency, not
  system-wide load, soak, spike, or fault-recovery limits.
- No UI acceptance is applicable because the change contains no frontend or
  browser behavior.
- The container is isolated by name, database, credentials, and port; it is
  not shared with another project.

## Follow-up

The next gate is development MR review for
`work/TurInv-031-production-db-lock-isolation-verification` into its matching
feature branch.
