# Actions

## Files Changed

- Added `.codex/config.toml`.
- Added `.codex/rules/default.rules`.
- Updated `AGENTS.md` with a pointer to the autonomous Git policy.
- Added this episode under `episodes/2026-07-10-codex-git-autonomy/`.

## Decisions

- Used `approval_policy = "never"` for project-level autonomous operation.
- Changed `sandbox_mode` to `workspace-write` so autonomous work remains constrained to the repository and cannot modify system files.
- Used project rules to allow `git add`, `git commit`, and `git push`.
- Put the commit message format in the `git commit` rule justification because command prefix rules are not regex validators.
- Did not commit the change because no task number was provided for the required `TurInv-[任务号]` format.
