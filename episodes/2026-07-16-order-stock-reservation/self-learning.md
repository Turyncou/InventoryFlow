# Self-Learning

## Signal

The preferred conditional update pattern did not pass the H2 concurrency test:
all concurrent order attempts succeeded against limited stock.

## Learning

For the current MVP stack, a pessimistic write lock around the inventory row is
the more reliable local proof for stock reservation. Conditional update remains
a possible production optimization, but it needs database-specific verification
before being promoted.

## Durable Rule

When implementing inventory concurrency in this project, include a concurrent
test that proves successful reservations do not exceed initialized inventory.
Do not rely on a SQL pattern unless that exact pattern passes the project test
database or a documented production-equivalent database check.
