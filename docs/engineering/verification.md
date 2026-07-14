# Verification Guide

Use this file to decide what proves correctness.

## Default Verification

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

## API Smoke Tests

If HTTP API behavior changes, include either:

- Automated integration tests, or
- Documented curl/HTTP smoke test results in `episodes/.../verification.md`.

## Completion Rule

Do not claim completion unless verification was run and the result is recorded, or the exact blocker is documented.

