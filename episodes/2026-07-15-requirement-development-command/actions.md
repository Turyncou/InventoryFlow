# Actions

- Added `harness/startup/start-requirement-development.ps1`.
- Added `docs/harness/requirement-development-command.md`.
- Added `docs/plans/requirements/README.md`.
- Updated `docs/harness/startup-context.md` and
  `docs/standards/project-tool-inventory.md`.
- Updated `docs/harness/context-map.md`, `AGENTS.md`, and
  `docs/plans/README.md`.
- Verified the script using `-NoBranch -AllowDirty` with a temporary
  `TurInv-999` test plan and removed the generated test artifact.
- Revised task-number semantics after user correction: task number belongs to
  the feature, work branches reuse the same number, and the second work branch
  uses the `-extra` suffix.
- Revised MR timing semantics after user correction: do not open or merge MR
  because a conversation ended; use feature readiness as the gate.
- Added cross-session progress tracking with `docs/plans/development-progress.md`
  and wired it into startup reads.
- Added project conversation command definition for `@start-requirement` after
  clarifying that the user wanted a command typed in the Codex dialog.
- Corrected the command boundary after user feedback: official Codex slash
  commands such as `/status` must not be redefined by project harness docs.
- Added repository-scoped Codex `SessionStart` hook configuration in
  `.codex/hooks.json`.
- Added `harness/hooks/codex-session-start-hook.ps1` to install a first-turn
  model scanning instruction when Codex starts or resumes inside InventoryFlow.
- Updated startup, hook, tool-inventory, progress, AGENTS, and context-map
  documentation to state that startup scanning is project-level, model-driven
  on the first user turn, and does not affect Codex sessions outside this
  repository.
- Revised requirement start behavior so users provide only the requirement
  description. The model now owns feature/release inference, similar-feature
  detection, and deciding whether to reuse an unfinished feature or create a new
  feature branch.
- Updated `harness/startup/start-requirement-development.ps1` so
  `-FeatureName`, `-FeatureBranch`, `-ReleaseBranch`, and `-TaskId` are optional
  override inputs rather than required user inputs.
- Added `docs/harness/superpower-skill-integration.md` to place Superpower
  skills into each feature-development stage.
- Updated AGENTS, context map, role-agent docs, user command docs, requirement
  command docs, and progress handoff to route agents through the Superpower
  stage map.
