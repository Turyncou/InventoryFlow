# Task

Implement TurInv-016 order stock reservation.

## Requirement

Users submit SKU and quantity. The system validates stock, freezes available
inventory atomically, creates a `CREATED` order, and writes a freeze ledger
record so concurrent requests cannot oversell.

## Branch

- Feature: `feature/TurInv-016-order-stock-reservation`
- Work: `work/TurInv-016-order-stock-reservation`
