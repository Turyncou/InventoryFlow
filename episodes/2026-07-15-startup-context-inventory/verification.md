# Verification

## Commands

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/collect-startup-context.ps1`
  - Exit code: 0
  - Result: wrote `.codex/cache/startup-context.md`.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-codex-with-context.ps1 --version`
  - Exit code: 0
  - Result: refreshed startup context, then printed `codex-cli 0.144.4`.
- `git status --short --ignored .codex/cache`
  - Exit code: 0
  - Result: `.codex/cache/` is ignored.
- `git diff --check`
  - Exit code: 0
  - Result: whitespace check passed; Git reported LF-to-CRLF warnings only.
- `codex debug prompt-input "startup context inventory"`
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
