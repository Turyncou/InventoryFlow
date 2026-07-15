# Verification

- `rg -n "start-requirement-development|@start-requirement|Preferred Skill Entry|native slash" AGENTS.md .agents docs episodes`
  - Exit code: 0.
  - Confirmed skill, compatibility shortcut, and documentation references.
- `Get-Content -Raw .agents/skills/common/start-requirement-development/SKILL.md`
  - Exit code: 0.
  - Confirmed required frontmatter and workflow body.
- `git diff --check`
  - Exit code: 0.
  - Only Git line-ending warnings were reported.
- `codex debug prompt-input "start requirement development skill"`
  - Exit code: 0.
  - Confirmed active Codex prompt input includes the new skill metadata.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 -Requirement "skill validation requirement" -FeatureName "skill-validation" -TaskId "TurInv-999" -NoBranch -AllowDirty`
  - Exit code: 0.
  - Confirmed the skill's underlying script still generates task, feature,
    work, and plan outputs without branch switching.
  - Removed the generated validation plan file afterward.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode syntax`
  - Exit code: 0.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode security`
  - Exit code: 0.
- `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/inventoryflow-checks.ps1 -Mode functional`
  - Exit code: 0.
  - Java compile and app functional checks skipped because no Maven or Gradle
    app project exists yet.
- `Test-Path docs/plans/requirements/TurInv-999-skill-validation.md`
  - Output: `False`.
  - Confirmed the validation artifact was cleaned up.
