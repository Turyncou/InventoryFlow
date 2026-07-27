# Self-Learning Review

## Capability Decisions

- Keep the Java syntax/style and verification gates; they caught a real style
  false positive before completion and provide repeatable evidence.
- Keep the concurrency guidance; the half-open single-probe rule is explicitly
  covered by concurrent tests.
- Refine PowerShell safety guidance with the Maven wrapper comma-selector rule
  and Java 17+ environment check.
- Do not add a new generic resilience skill yet; the executor is project code,
  and its retry policy still needs a real external-client integration signal.

## Durable Changes

- Updated `using-powershell-safely` and `docs/harness/learning-signals.md`.
- Future integrations must decide idempotency and managed thread ownership
  before enabling retries for business operations.
