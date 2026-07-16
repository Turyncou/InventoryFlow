# Verification

Commands run:

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Key output: syntax checks passed.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Key output: security checks passed; 16 changed files scanned.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
  - Key output: Java compile skipped because no Maven or Gradle app project exists yet; functional checks passed.
