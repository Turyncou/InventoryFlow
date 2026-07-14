# Actions

- Added `harness/hooks/inventoryflow-checks.ps1` as the shared check runner.
- Added `harness/hooks/install-git-hooks.ps1` to configure `core.hooksPath`.
- Added `.githooks/pre-commit`, `.githooks/commit-msg`, and `.githooks/pre-push`.
- Added `.codex/hooks.json` with a `Stop` hook and a main/master push guard.
- Added `docs/harness/hooks.md` to document checks and workflow placement.
- Updated `AGENTS.md` with hook navigation.
- Updated `docs/harness/context-map.md` to route hook changes to the hook guide.
- Fixed `install-git-hooks.ps1` so failed `git config` writes fail visibly.
- Fixed `.codex/rules/default.rules` after Codex reported `decision = "deny"` is not accepted by the current rules parser.
- Kept main/master push blocking in `.codex/hooks.json` and `.githooks/pre-push`.
- Added `harness/hooks/codex-stop-hook.ps1` so Codex Stop hooks preserve stdout for optional Stop hook JSON and send normal check logs to stderr.
- Root-cause evidence: `codex.exe` contains `hooks\src\events\stop.rs`, `hook returned invalid stop hook JSON output`, and Stop output fields including `continue`, `stopReason`, `suppressOutput`, and `systemMessage`; the direct project Stop check wrote human logs to stdout.
- Revised the Stop hook adapter so failed checks write an actionable continuation prompt to stderr and exit with code `2`, which matches the Codex failure-path evidence found in `codex.exe`.
- Updated shared hook checks to emit visible start, per-check, failure, and success messages.
- Updated the Codex PreToolUse main/master push block to print an explicit user-visible reason before exiting.
- Revised the Codex Stop hook to create conversation-visible reporting: successful checks now prompt the agent once to show a `Hook Summary` in the conversation, then the next Stop hook pass allows completion.
- Fixed the Stop hook prompt marker to use the system temp directory and removed `[Console]` calls so the hook does not fail under restricted project writes or constrained PowerShell language mode.
