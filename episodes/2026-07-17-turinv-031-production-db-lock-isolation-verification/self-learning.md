# Self-Learning Review

## Task

Implement the next goal-driven requirement and verify database-specific locking.

## Evidence

H2 concurrency tests already passed, while PostgreSQL verification exposed the
real database behavior and the local Testcontainers named-pipe limitation.

## What Worked

The explicit `production-db` profile kept the fast suite green while making the
real database gate discoverable and non-silent.

## Friction

Docker CLI and the Java Testcontainers client did not agree on the available
named-pipe endpoint; the first run failed before Spring connected. A second
failure showed that merely setting a different named-pipe value did not make
the current Docker Desktop context usable by Testcontainers.

## Capability Gap

The project had a high-concurrency standard but no production database test
profile, database-specific reference, or project-owned container runner. The
fallback contract also needed to reject arbitrary PostgreSQL instances.

## Capability To Solidify

Keep production database verification separate from fast tests, require real
database evidence for database claims, and provide one project-owned container
runner when Docker Desktop/Testcontainers discovery is incompatible. Never
accept another project's database as a fallback.

## Generality

Applies to all future persistence, locking, isolation, transaction, and query
behavior changes.

## Proposed Persistence

Keep the new capability in the design, verification guide, local reference,
Maven profile, test class, and capability pool registry.

## Replay Check

Future database features can run the default suite first, then
`harness/testing/run-production-db-test.ps1`. The runner starts or reuses only
`inventoryflow-postgres-test`; an unavailable Docker environment fails visibly,
and H2 is never substituted for database-specific evidence.

## Safety Check

No production data is used by default; credentials are supplied through process
environment variables and are not committed.

## Decision

`solidify`.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| High-concurrency test standard | `docs/standards/high-concurrency-testing.md` | keep | Existing rule correctly identified H2 limitation. |
| Production database verification | TurInv-031 design/test/profile | keep | New owner closes R-021-01 without duplicating concurrency guidance. |
| Testcontainers reference | `docs/references/testcontainers-production-db-reference.md` | keep | Localized source summary supports the test boundary. |
| Project-owned database runner | `harness/testing/run-production-db-test.ps1` | keep | Prevents cross-project database reuse and makes the Docker Desktop workaround repeatable. |
