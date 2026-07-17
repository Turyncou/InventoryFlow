# Verification

- `\.\mvnw.cmd test`: passed, 23 tests, exit code 0. The production-db tag is
  intentionally excluded from the default suite.
- An earlier explicit fallback run used another project's PostgreSQL
  container and is rejected as invalid evidence for this feature.
- Production test contract: 10 concurrent attempts, 5 successful orders, zero
  available stock, 5 frozen units, 5 freeze ledger rows.
- First Testcontainers-only attempt: failed explicitly because the Java Docker
  API probe returned an invalid environment; no H2 fallback occurred.
- Clean project-container verification remains required; no cross-project
  container may be substituted.
- `git diff --check`: passed.
- Load, soak, spike, and fault testing: deferred; this feature establishes the
  database correctness prerequisite.
