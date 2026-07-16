# TurInv-015 Product Inventory Foundation

## Goal

Build the product and inventory data foundation for later order reservation,
payment deduction, cancellation, and ledger features.

## Scope

- Persist products with a stable SKU and display name.
- Persist inventory by product with `availableQuantity` and `frozenQuantity`.
- Initialize inventory through an application service and REST API.
- Enforce non-negative stock quantities.
- Provide read APIs for product and inventory state.

## Out Of Scope

- Order creation and stock freezing.
- Payment confirmation and stock deduction.
- Order cancellation and stock release.
- Inventory ledger persistence beyond preparing package boundaries.

## Design

Use Spring Data JPA with H2 for tests. `Product` owns SKU and name. `Inventory`
references a product with a one-to-one relationship and tracks available and
frozen quantity as non-negative long values.

`ProductInventoryService` owns product creation and inventory initialization.
It validates request values, prevents duplicate SKU creation, and creates both
product and inventory records in one transaction. Controllers stay thin and
delegate business rules to the service.

## Acceptance Criteria

- Creating product inventory stores product and inventory rows atomically.
- Duplicate SKU creation fails explicitly.
- Negative initial quantity fails explicitly.
- Reading by SKU returns product and inventory quantities.
- `app\mvnw.cmd test` passes.
- Hook syntax, security, and functional checks pass.

