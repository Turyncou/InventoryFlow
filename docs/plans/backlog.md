# Backlog

Record accepted but unscheduled work here after requirements are analyzed.

## Items

- Implement the Java Spring Boot InventoryFlow application under `app/`.
- Add real CI workflow files when build commands stabilize.
- Migrate legacy topic documents into layered docs as they are revised.
- Add executable high-concurrency test tooling and scripts, such as k6, JMeter,
  Gatling, or wrk, for order creation, payment callback, and cancellation
  flows.
- Add production-equivalent database verification for lock/isolation behavior;
  H2-only tests are not enough for production-grade concurrency claims.
- Create the actual frontend application package for InventoryFlow operator
  workflows.
- Add frontend verification tooling: build/typecheck, Playwright browser tests,
  axe accessibility checks, and screenshot or visual-regression evidence.
