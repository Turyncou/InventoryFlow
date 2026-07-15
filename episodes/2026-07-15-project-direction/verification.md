# Verification

- `rg -n "project-direction|inventory and order consistency|oversell|duplicate deduction|ledger" AGENTS.md docs episodes`
  - Exit code: 0.
  - Confirmed stable direction and routing references exist.
- `git diff --check`
  - Exit code: 0.
  - Only Git line-ending warnings were reported.
- `codex debug prompt-input "InventoryFlow project direction"`
  - Exit code: 0.
  - Confirmed Codex-facing prompt input includes the updated project identity.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0.
  - Java/static and CI checks skipped because no changed Java or workflow files
    were present.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0.
  - Security pattern check scanned 15 files.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0.
  - Java compile and app functional checks skipped because no Maven or Gradle
    app project exists yet.
