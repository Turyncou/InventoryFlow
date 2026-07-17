# Verification Guide

Use this file to decide what proves correctness.

## Default Verification

Run Java syntax and coding-style checks from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/java-syntax-style-agent.ps1 -Compile
```

From `app/`, run:

```bash
./mvnw test
```

On Windows:

```powershell
.\mvnw.cmd test
```

If the Maven wrapper does not exist yet, use the build command introduced by the current task and document it in the episode.

## Required Test Themes

Business logic changes should include tests for relevant invariants:

- No overselling under concurrent order creation.
- Payment callback idempotency.
- Legal and illegal order status transitions.
- Inventory ledger creation for freeze, deduct, and release.
- Transaction behavior when a business operation fails.

## High-Concurrency And Availability Verification

InventoryFlow is a high-concurrency, high-availability oriented system. When a
change affects inventory, orders, payments, ledgers, locking, transactions, or
API contracts, also follow `docs/standards/high-concurrency-testing.md`.

At minimum, include deterministic JUnit concurrency/idempotency tests. For
release readiness, record whether API load, stress, soak, spike, fault, or
performance regression testing was run or explicitly deferred.

Do not claim production-grade high-concurrency readiness from H2-only tests.
Database-specific lock and isolation behavior must be verified against a
production-equivalent database before that claim is made.

## API Smoke Tests

If HTTP API behavior changes, include either:

- Automated integration tests, or
- Documented curl/HTTP smoke test results in `episodes/.../verification.md`.

## Frontend And UI Acceptance Verification

Frontend features use `TurFro-###` task numbers and must run through
`.agents/agents/frontend-development-agent.md` plus
`.agents/agents/ui-acceptance-agent.md`.

Every frontend change must also run
`harness/hooks/frontend-standards-agent.ps1`, which applies the summarized
standard from `docs/references/frontend-development-standard.md` and runs
available `npm` lint, typecheck, test, and build scripts.

When a change affects browser UI, frontend routes, components, API clients,
styles, accessibility, or visual behavior, include the applicable checks:

- frontend package build or typecheck once a frontend package exists;
- unit or component tests for frontend logic;
- Playwright browser flow tests for changed user journeys;
- accessibility scan with axe or equivalent tooling;
- desktop and mobile viewport evidence;
- screenshots, snapshots, or visual-regression evidence for changed visual
  surfaces.

If no frontend package or UI test runner exists yet, record that as a blocker
or explicit deferred setup item. Do not mark a `TurFro` feature ready for MR
without UI acceptance evidence unless the change is documentation-only or
non-visual tooling.

For production-equivalent database verification, run the explicit Maven
profile `.\mvnw.cmd -Pproduction-db -Dtest=PostgreSqlOrderConcurrencyTests
test`. The default `.\mvnw.cmd test` intentionally excludes the
`production-db` tag so local unit verification does not silently substitute for
the real database gate.

## Completion Rule

Do not claim completion unless verification was run and the result is recorded, or the exact blocker is documented.
