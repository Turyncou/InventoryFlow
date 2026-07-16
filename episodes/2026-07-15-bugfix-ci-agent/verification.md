# Verification

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: Java syntax/style agent ran; CI constraints agent ran and skipped because no changed GitHub workflow files exist.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Result: Codex policy ok; security pattern scan passed for changed files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
  - Result: Java syntax/style agent ran; compile and app tests skipped because no Maven or Gradle app project exists yet.
- `codex debug prompt-input "bugfix agent and CI constraints"`
  - Exit code: 0
  - Result: Codex-facing prompt input assembled successfully.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness\hooks\inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: rerun after hook documentation update; CI constraints agent invoked successfully and skipped because no changed GitHub workflow files exist.
