# Task

Explore the next valuable requirement and implement production-equivalent
database lock/isolation verification for InventoryFlow.

## Acceptance

- PostgreSQL Testcontainers dependencies and an explicit production-db test
  profile exist.
- Concurrent order freezing is verified against PostgreSQL or an explicitly
  configured PostgreSQL instance, never silently H2.
- Default Maven tests remain green.
- Requirement, design, reference, verification, and self-learning evidence are
  persisted.

## Non-Goals

No production deployment, benchmark, retry policy, schema migration, or change
to the business locking algorithm.
