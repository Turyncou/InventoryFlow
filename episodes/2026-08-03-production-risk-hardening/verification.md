# Verification

- `npm ci --ignore-scripts`: exit 0.
- `npm run typecheck`: exit 0.
- `npm test -- --run`: 2 tests passed.
- `npm run build`: exit 0.
- `npm run test:e2e`: 6 tests passed, including axe checks.
- `app\\mvnw.cmd test`: 35 tests passed.
- `harness/deployment/run-production-smoke.ps1`: read-only health check passed.
- `...run-production-smoke.ps1 -RunBusinessFlow`: local business flow passed.
- `run-production-db-test.ps1`: PostgreSQL concurrency test passed and cleanup ran.
- `run-traffic-governance-test.ps1`: 209 checks passed; 71 bounded admissions rejected,
  0 health failures, 0 unexpected overload responses.
- `java-syntax-style-agent.ps1 -Compile`: exit 0.
- `git diff --check`: exit 0.
