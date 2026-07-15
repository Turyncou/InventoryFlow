# Verification

- `app\mvnw.cmd test`
  - Initial RED exit code: 1.
  - Expected failure: missing `HealthController`.
- `app\mvnw.cmd test`
  - GREEN exit code: 0.
  - Result: 3 tests passed, 0 failures, 0 errors.
- `app\mvnw.cmd package`
  - Exit code: 0.
  - Produced `app/target/inventoryflow-0.1.0-SNAPSHOT.jar`.
- Runtime smoke test:
  - Started jar with `--server.port=18080`.
  - `GET http://localhost:18080/api/health` returned:
    `{"status":"UP","service":"InventoryFlow"}`.
  - The test process was stopped afterward.

Notes:

- Maven Central timed out from this environment. The local Maven runner writes
  an ignored settings file that mirrors `central` to Aliyun public repository.
- Spring Initializr metadata returned `4.1.0.RELEASE`, but Maven Central search
  showed `spring-boot-starter-parent` latest available as `3.5.3`, so this
  feature uses `3.5.3`.
