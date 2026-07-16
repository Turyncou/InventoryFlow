# Final Report

## Task

Added project hook workflow gates for autonomous Codex/Git development.

## Context Used

Harness routing, evolution, episode, Codex policy, Git branching policy, and engineering verification documents.

## Files Changed

- `.codex/hooks.json`
- `.githooks/pre-commit`
- `.githooks/commit-msg`
- `.githooks/pre-push`
- `harness/hooks/inventoryflow-checks.ps1`
- `harness/hooks/install-git-hooks.ps1`
- `docs/harness/hooks.md`
- `AGENTS.md`
- `docs/harness/context-map.md`

## Verification

Syntax, security, functional, stop, and commit-message checks passed. Branch gates correctly blocked pre-commit and pre-push on `main`.

After Codex reported that `decision = "deny"` is invalid in `.codex/rules/default.rules`, the rules file was changed to allow-only rules and verified with `codex debug prompt-input "rules parse final check"`.

After Codex reported invalid Stop hook JSON output, the failure was attributed to the Stop hook stdout contract: Codex parses non-empty Stop hook stdout as structured JSON. The direct project check wrote human logs to stdout, so `.codex/hooks.json` was routed through `harness/hooks/codex-stop-hook.ps1`; the adapter preserves stdout for Codex JSON, sends normal check logs to stderr, and converts failed checks into a continuation prompt with exit code `2`.

All hook paths are intended to remain user-visible: Git hooks print normal progress, while Codex hooks print diagnostics on stderr to avoid corrupting stdout protocol output.

The Stop hook now also creates conversation-visible output: on a successful first pass it asks the agent to show a concise `Hook Summary` to the user, then a second pass allows completion.

The Stop hook marker now lives in the system temp directory and the script avoids `[Console]` calls, preventing failures caused by restricted project writes or constrained PowerShell language mode.

## Failure Attribution

Git hook installation could not be completed because the managed sandbox denied writes to `.git/config`. The installer now fails visibly when this happens.

## Remaining Risks

Codex hook trust/loading may require the user to approve or enable project hooks in their local Codex UI. Functional checks will become active once `app/` exists. Main/master push blocking now relies on hooks rather than Codex `deny` rules because the current rules parser rejects that decision value.
