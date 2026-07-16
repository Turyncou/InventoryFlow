# Verification

## Failed First

- `app\mvnw.cmd -Dtest=OrderServiceTests test`
  - Initial conditional JPQL update implementation failed the concurrency test:
    10 orders succeeded against 5 units of stock.

## Passing

- `app\mvnw.cmd -Dtest=OrderServiceTests test`
  - 3 tests passed after switching to pessimistic locking.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`
  - 2 tests passed.
- `app\mvnw.cmd test`
  - 14 tests passed.

## Evidence

The concurrency test starts 10 competing one-unit order attempts against 5
units of stock and verifies exactly 5 successful orders, 0 available stock, and
5 frozen stock.
