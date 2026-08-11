# Actions

- Added `SecurityConfig` with public health, read-only reads, and operator-only
  mutations.
- Added BCrypt password encoding and local/prod credential configuration.
- Added security request tests for 200/401/403 behavior and updated controller
  tests to use an explicit operator test identity.
- Added frontend Basic Auth request configuration and Compose environment/build
  argument wiring.
- Fixed idempotent cleanup in `start-inventoryflow-postgres.ps1` after the
  production database gate exposed a missing-container failure.
