# Verification

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: JSON skipped because no changed JSON files; Codex policy ok; Java static check skipped because no changed Java files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Result: Codex policy ok; security pattern scan passed for changed files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
  - Result: Java syntax/style agent ran; compile and app tests skipped because no Maven or Gradle app project exists yet.
- `codex debug prompt-input "correction to capability self learning"`
  - Exit code: 0
  - Result: Codex-facing prompt input assembled successfully.
