# Actions

- Added `docs/standards/high-concurrency-testing.md` as the durable testing
  standard.
- Updated `docs/engineering/verification.md` with high-concurrency and
  high-availability verification rules.
- Updated `.agents/agents/testing-agent.md` so test planning includes load,
  stress, soak, spike, fault recovery, and performance regression coverage.
- Updated `docs/harness/context-map.md` so Java implementation and release
  readiness work reads the new standard.
- Updated `docs/plans/current-iteration.md`,
  `docs/plans/development-progress.md`, and `docs/plans/backlog.md` to reflect
  the new direction and deferred executable load-test tooling.

## Important Decision

H2-based tests can prove local invariants, but the repository must not claim
production-grade high-concurrency readiness until database-specific locking and
isolation behavior is verified against a production-equivalent database.
