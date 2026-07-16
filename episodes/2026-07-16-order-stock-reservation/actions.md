# Actions

- Fast-forwarded `feature/TurInv-016-order-stock-reservation` to
  `release/0.1.0`.
- Merged the updated feature baseline into
  `work/TurInv-016-order-stock-reservation`.
- Added `Inventory.freeze` and pessimistic inventory lookup by SKU.
- Added order entity, status enum, repository, service, controller, request,
  and snapshot DTO.
- Added inventory ledger entity, event type, and repository.
- Added service, API, insufficient stock, ledger, and concurrency tests.
- Removed the unused conditional JPQL update path after concurrency testing
  showed it was not reliable under H2.
