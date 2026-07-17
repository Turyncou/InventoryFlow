# Requirement Development Start

Generated: 2026-07-17T10:26:15.2014403+08:00

## Requirement

生产等价数据库锁与隔离验证

## Adopted Scope

- Add a PostgreSQL Testcontainers integration-test profile for the app.
- Run the existing concurrent order-freeze invariant against PostgreSQL rather
  than only H2.
- Verify no overselling, exact frozen quantity, and one freeze ledger event per
  successful order.
- Keep H2 tests as fast local checks; do not claim production-equivalent
  database confidence from H2 alone.

## Acceptance Criteria

- When Docker is available, the PostgreSQL integration test starts a disposable
  database and Spring Boot connects to it through dynamic test properties.
- Given 5 available units and 10 concurrent one-unit order attempts, exactly 5
  orders succeed, available stock is 0, frozen stock is 5, and 5 freeze ledger
  rows exist.
- The test fails clearly when Docker/Testcontainers cannot provide the required
  database; it is not silently reported as a passing H2 test.
- Existing Maven tests remain green.
- The production-equivalent gate runs explicitly with
  `.\mvnw.cmd -Pproduction-db -Dtest=PostgreSqlOrderConcurrencyTests test`.
- If Docker API discovery is unavailable, the same gate may use only the
  repository-owned container created by
  `harness/testing/start-inventoryflow-postgres.ps1`, through the printed
  `INVENTORYFLOW_POSTGRES_URL`, `INVENTORYFLOW_POSTGRES_USER`, and
  `INVENTORYFLOW_POSTGRES_PASSWORD` values.

## Non-Goals

No production database deployment, migration tool, performance benchmark,
deadlock retry policy, or change to inventory locking code.

## Branches

- Feature branch: feature/TurInv-031-production-db-lock-isolation-verification
- Work branch: work/TurInv-031-production-db-lock-isolation-verification
- Current branch after command: work/TurInv-031-production-db-lock-isolation-verification
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: production-db-lock-isolation-verification
- Supplied feature branch: (none)
- Reused feature branch: (none)
- Release branch: release/0.1.0
- Extra work branch: False
- Task prefix: TurInv

## Startup Context

- Local snapshot: .codex/cache/startup-context.md
- Stable tool inventory: docs/standards/project-tool-inventory.md

## Required Reading

- AGENTS.md
- docs/harness/context-map.md
- docs/domain/domain-rules.md
- docs/domain/invariants.md
- docs/domain/state-machine.md
- docs/engineering/technical-guidelines.md
- docs/engineering/verification.md


## Next Steps

- Clarify acceptance criteria and non-goals.
- Choose the responsible role agent.
- Write or update feature design under docs/design/.
- Implement on the work branch only.
- Run verification before MR.
- Run self-learning review after feature completion.
