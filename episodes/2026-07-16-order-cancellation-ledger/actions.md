# Actions

- Synced TurInv-018 feature/work branches to the release containing TurInv-017.
- Added `Inventory.releaseFrozen`.
- Added `InventoryOrder.cancel`.
- Added `RELEASE` ledger event type.
- Added `OrderService.cancelOrder`.
- Added `POST /api/orders/{orderId}/cancel`.
- Added service and API tests for successful cancellation and illegal
  cancellations.
