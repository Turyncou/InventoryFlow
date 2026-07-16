# Self-Learning

## Signal

The first concurrent payment test failed because setup data was created inside
the test method's transaction and was invisible to worker threads.

## Learning

Concurrency tests must avoid wrapping setup and assertions in one uncommitted
test transaction when worker threads call transactional services. Setup must be
committed before concurrent workers run, otherwise the test verifies isolation
artifacts instead of business behavior.

## Durable Rule

For InventoryFlow concurrency tests, do not use class-level `@Transactional`
when worker threads need to observe setup data. Prefer unique test data and
service-level transactions.
