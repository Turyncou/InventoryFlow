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
- Added project conversation command definitions for `/status` and `/progress`
  after clarifying that the user wanted commands typed in the Codex dialog.
