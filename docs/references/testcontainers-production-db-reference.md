# Production Database Test Reference

This is a local summary for agents. The repository does not require reading
external URLs during normal implementation.

## Sources

- Spring Boot Reference Documentation, “Testcontainers”, Spring team, current
  3.x reference, retrieved 2026-07-17.
- PostgreSQL Documentation, “Explicit Locking”, PostgreSQL Global Development
  Group, version 17 reference, retrieved 2026-07-17.
- Spring Framework Reference Documentation, “Transaction Management” and
  “Integration Testing”, Spring team, current 6.x reference, retrieved
  2026-07-17.

## Reusable Guidance

- Testcontainers can start real backend services in Docker for JUnit tests and
  Spring Boot can receive container connection properties dynamically.
- PostgreSQL row-level `FOR UPDATE` locking blocks competing updates and row
  locks until the transaction ends; a test must exercise the real transaction
  boundary to validate this behavior.
- Spring test-managed transactions are thread-bound. Concurrent worker tests
  must invoke the application service from worker threads and must not rely on
  a test method's transaction to represent all workers.
- ORM tests should flush or use service methods that flush before asserting
  persistence results, otherwise the test can produce a false positive.

## Application Mapping

InventoryFlow's `@Lock(PESSIMISTIC_WRITE)` repository queries and
`@Transactional` order service are the behavior under test. H2 remains useful
for fast checks but is not a substitute for PostgreSQL lock/isolation evidence.
