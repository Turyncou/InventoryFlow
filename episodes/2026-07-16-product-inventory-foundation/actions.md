# Actions

- Added `docs/design/TurInv-015-product-inventory-foundation.md`.
- Added `docs/plans/TurInv-015-product-inventory-foundation-implementation.md`.
- Added JPA and H2 dependencies in `app/pom.xml`.
- Configured H2 and Hibernate schema generation in `app/src/main/resources/application.yml`.
- Added product and inventory entities plus repositories.
- Added `ProductInventoryService` and immutable snapshot DTO.
- Added product inventory create/read REST API.
- Added `BusinessException` and API exception response mapping.
- Added service and controller tests.
- Updated `docs/plans/development-progress.md`.
- Fixed Java hook constructor and record false positives.
- Fixed `inventoryflow-checks.ps1` to propagate child checker failures.
