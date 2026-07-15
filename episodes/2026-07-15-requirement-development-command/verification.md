# Verification

## Commands

- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 -Requirement "测试需求启动命令" -FeatureName "command-test" -TaskId "TurInv-999" -NoBranch -AllowDirty`
  - Exit code: 0
  - Result: refreshed startup context and generated a temporary requirement
    plan without switching branches.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 -Requirement "测试任务号归属" -FeatureName "command-test" -TaskId "TurInv-999" -NoBranch -AllowDirty -ExtraWork`
  - Exit code: 0
  - Result: generated `feature/TurInv-999-command-test` and
    `work/TurInv-999-command-test-extra`, proving feature and work branches
    reuse the same task number.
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

## Correction Verification

- Current branch was renamed to `work/TurInv-012-requirement-dev-command-extra`
  before committing the correction.
- Updated branch policy hook accepts the `-extra` suffix and blocks `-v2` style
  replacement suffixes.
- MR timing rule was added to branch policy, MR policy, MR agent, requirement
  command docs, and learning signals.
- Cross-session progress rule was added to AGENTS, context map, startup context
  docs, startup snapshot recommended reads, and plan-layer documentation.
- Project conversation command docs were corrected in
  `docs/harness/user-commands.md`; `@start-requirement` is the project command,
  while official Codex slash commands such as `/status` are explicitly not
  project commands.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/collect-startup-context.ps1`
  - Exit code: 0
  - Result: refreshed startup snapshot after adding command docs.
- `rg -n "/status|/progress|@start-requirement" AGENTS.md docs episodes .agents harness .codex`
  - Exit code: 0
  - Result: `/status` remains only in official-command-boundary explanations,
    and project command references use `@start-requirement`.
- `codex debug prompt-input "project conversation command boundary"`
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
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/collect-startup-context.ps1`
  - Exit code: 0
  - Result: refreshed `.codex/cache/startup-context.md`.
- `Select-String -Path .codex/cache/startup-context.md -Pattern "Recommended Startup Reads|development-progress|AGENTS.md|context-map"`
  - Exit code: 0
  - Result: startup snapshot recommends `AGENTS.md`,
    `docs/plans/development-progress.md`, and `docs/harness/context-map.md`.
- `codex debug prompt-input "cross session development progress"`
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
