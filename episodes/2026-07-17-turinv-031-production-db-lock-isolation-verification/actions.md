# Actions

- Selected R-021-01 and started `TurInv-031` automatically from the project
  exploration command.
- Added Testcontainers 1.21.3, PostgreSQL JDBC test dependency, and the
  `production-db` Maven profile.
- Added `PostgreSqlOrderConcurrencyTests` for lock-backed oversell prevention.
- Diagnosed Docker Desktop named-pipe incompatibility in the Java process and
  added an explicit PostgreSQL environment fallback.
- The first verification used another project's container through an explicit
  fallback; this is rejected as invalid evidence for this feature.
- Added `harness/testing/start-inventoryflow-postgres.ps1` and restricted the
  fallback connection to its fixed URL and credentials.
- Added `harness/testing/run-production-db-test.ps1` so the project-owned
  container is started and used by the production gate in one command.
- After the Docker mirror configuration was corrected, created the owned
  container and passed the production PostgreSQL concurrency gate.
