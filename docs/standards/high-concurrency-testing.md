# High-Concurrency Testing Standard

InventoryFlow targets high-concurrency and high-availability scenarios. Tests
must prove both correctness and operational behavior under load when a change
touches inventory, order state, payment callbacks, ledger records, persistence,
or external API contracts.

## Test Levels

- Correctness concurrency tests: deterministic JUnit tests for races,
  idempotency, locking, transaction boundaries, and illegal state transitions.
- API load smoke tests: short local runs that exercise key endpoints with
  parallel requests and verify no invariant breaks.
- Stress tests: increasing load until latency, errors, or resource saturation
  define a limit.
- Soak tests: sustained load over time to reveal leaks, connection starvation,
  slow degradation, or log/error growth.
- Spike tests: sudden traffic bursts for payment callbacks, order creation, and
  cancellation.
- Fault and recovery tests: database timeout, duplicate requests, retry storms,
  process restart assumptions, and rollback behavior.
- Performance regression tests: compare latency and throughput after changes to
  locking, queries, transactions, schema, or serialization.

## Required For Feature Types

Run or explicitly defer high-concurrency testing when a feature changes:

- inventory freeze, deduct, or release;
- payment callback idempotency;
- order state transitions;
- ledger persistence;
- database locking, indexes, transactions, or query shape;
- public API behavior used by order/payment flows.

Documentation-only, harness-only, or isolated validation changes may mark these
tests as not applicable, but the MR or episode must say why.

## Minimum Evidence

Every affected feature must include:

- JUnit concurrency or idempotency tests for business invariants;
- full Maven test result;
- hook result for syntax, security, and functional checks;
- an episode `verification.md` entry naming any load, stress, soak, spike, or
  fault test that was run or explicitly deferred.

Before release readiness, the release MR must summarize:

- max concurrency or load profile tested;
- pass/fail result;
- observed invariant checks;
- known performance or availability limits;
- deferred tests and reason.

## Tooling

Use the simplest tool that proves the risk:

- JUnit and Spring tests for deterministic races and idempotency.
- k6, JMeter, Gatling, or wrk for API load/stress tests when introduced.
- Testcontainers or a production-like database for database-specific locking
  and isolation checks when H2 is insufficient.

Do not claim production-grade high-concurrency readiness from H2-only tests.
H2 can prove local invariants, but database-specific behavior must be verified
against a production-equivalent database before release claims depend on it.
