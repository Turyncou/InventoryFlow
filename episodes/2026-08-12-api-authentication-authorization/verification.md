# Verification

- `app\\mvnw.cmd -Dtest=SecurityEndpointTests test`: 3 tests passed.
- `app\\mvnw.cmd test`: 38 tests passed after fixing the WebMvcTest security
  slice configuration.
- `java-syntax-style-agent.ps1 -Compile`: passed.
- `npm run typecheck`, `npm test -- --run`, `npm run build`: passed; 2 frontend
  tests passed.
- `npm run test:e2e`: 6 desktop/mobile and axe tests passed.
- Both production Compose files pass `docker compose config` with the example
  environment.
- Security hook passed with 24 files scanned.
- `run-production-db-test.ps1`: PostgreSQL concurrency test passed and owned
  test container cleanup completed.
- `git diff --check`: passed.
