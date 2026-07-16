# Verification

- `git diff --check`
  - Exit code: 0
  - Result: whitespace check passed.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: syntax checks passed; Java static check skipped because no Java
    files changed.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Result: security pattern check passed for seven changed files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
  - Result: Maven test suite passed with 23 tests, 0 failures, 0 errors, 0
    skipped.

## Deferred Verification

Executable load, stress, soak, spike, and fault tooling was not added in this
task. The work defines when those checks are required and adds backlog items for
future executable tooling.
