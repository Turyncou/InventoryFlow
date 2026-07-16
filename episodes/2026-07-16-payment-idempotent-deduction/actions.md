# Actions

- Synced TurInv-017 feature/work branches to the release containing TurInv-016.
- Added `PaymentConfirmation` and repository keyed by `paymentId`.
- Added `PaymentService` and `PaymentController`.
- Added `Inventory.deductFrozen` and `InventoryOrder.markPaid`.
- Added pessimistic order lookup for payment processing.
- Added `DEDUCT` ledger event type.
- Added service, API, repeated callback, concurrent callback, and illegal
  second payment tests.
- Updated harness flow docs to clarify high-concurrency/high-availability
  direction and cross-feature parallelization limits.
