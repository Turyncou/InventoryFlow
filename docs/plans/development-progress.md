# Development Progress

This file is the first progress document to read when starting or resuming a
Codex session for InventoryFlow.

Keep it concise and current. It should summarize the latest development state,
not replace episodes, design documents, or Git history.

## Startup Rule

Every new session must read this file after `AGENTS.md` and before planning or
editing.

## Current Active Feature

- Task number: `TurInv-012`
- Feature branch: `feature/startup-context-inventory`
- Active work branch: `work/TurInv-012-requirement-dev-command-extra`
- Feature scope: startup context, project tool inventory, requirement
  development start command, and cross-session continuity.
- Status: in progress.

## Current Work Summary

- Project business direction has been stabilized:
  `docs/stable/project-direction.md` defines InventoryFlow as a realistic
  inventory and order consistency system focused on inventory, order, payment,
  cancellation, and ledger traceability.
- Startup context scanning is initiated by the model on the first user turn
  after project startup or resume. The project-level Codex `SessionStart` hook
  only installs that first-turn scan instruction.
- Requirement development start command exists.
- Requirement development is now exposed as the repository-level project skill
  `$start-requirement-development`; `@start-requirement` remains only as a
  compatibility conversation shortcut, and native `/` commands remain Codex
  owned.
- Requirement development now expects the user to provide only the requirement
  description. The model scans existing release, feature, work, and requirement
  plan context to decide whether to reuse an unfinished feature or create a new
  feature from the current/latest release.
- Superpower skill usage is being integrated into each feature-development
  stage through `docs/harness/superpower-skill-integration.md`.
- Task-number ownership and MR timing rules have been corrected:
  - one feature owns one `TurInv-###`;
  - work and bugfix branches reuse the feature task number;
  - a second work branch uses `-extra`;
  - MR is opened only when the feature slice is complete, verified, accepted,
    and self-learning evidence exists.
- Cross-session progress tracking is being added in this work branch.
- The prior misunderstanding around startup scanning was corrected: the hook
  must not scan for the model or inject captured scan output; the model must
  actively run the scan before handling the first user request.

## Open Items

- Keep this file updated at the end of meaningful development sessions.
- Do not open or merge an MR only because the conversation ends.
- When this feature is complete, run verification, update self-learning, then
  prepare MR evidence for `work/* -> feature/*`.

## Latest Verification Snapshot

- Branch policy accepted `work/TurInv-012-requirement-dev-command-extra`.
- Syntax, security, and functional harness checks passed for the prior
  TurInv-012 correction.
- Java compile remains skipped until an `app/` Maven or Gradle project exists.

## Handoff Notes

- Prefer continuing on the current active work branch unless the user starts a
  separate feature.
- Project conversation commands are defined in `docs/harness/user-commands.md`.
  `$start-requirement-development` is the preferred skill entry for starting
  requirement development. `@start-requirement` remains a compatibility
  shortcut. Official Codex slash commands such as `/status` are not project
  commands.
- Use `docs/harness/requirement-development-command.md` for requirement start
  command behavior.
- Use `docs/harness/git-branching-policy.md` for task-number and branch rules.
