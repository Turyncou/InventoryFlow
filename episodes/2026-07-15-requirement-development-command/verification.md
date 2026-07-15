# Verification

## Commands

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 -Requirement "测试需求启动命令" -FeatureName "command-test" -TaskId "TurInv-999" -NoBranch -AllowDirty`
  - Exit code: 0
  - Result: refreshed startup context and generated a temporary requirement
    plan without switching branches.
- Deleted the temporary `docs/plans/requirements/TurInv-999-command-test.md`
  test artifact.
- `git diff --check`
  - Exit code: 0
  - Result: whitespace check passed; Git reported LF-to-CRLF warnings only.
- `codex debug prompt-input "requirement development command"`
  - Exit code: 0
  - Result: Codex prompt input rendered successfully.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0
  - Result: syntax checks passed.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0
  - Result: security checks passed.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0
  - Result: functional checks passed; Java compile skipped because no Maven or
    Gradle app project exists yet.
