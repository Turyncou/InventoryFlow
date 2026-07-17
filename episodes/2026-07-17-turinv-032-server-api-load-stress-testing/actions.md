# Actions

- Added `harness/testing/k6/server-load-test.js` for inventory, order, payment replay, and cancellation workflows.
- Added `harness/testing/run-server-load-test.ps1` with explicit profile and target parameters.
- Added design, requirement, localized k6 reference, capability catalog, tool inventory, and navigation updates.
- Used a Spring Boot process on local port 18080 and a unique k6-created SKU fixture.
- Pulled `grafana/k6` and ran the three profiles against the local service.
