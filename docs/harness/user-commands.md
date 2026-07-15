# User Conversation Commands

This file defines project-level conversation commands for InventoryFlow.

These commands are handled by the agent through project instructions. They are
not Codex CLI native slash-command registrations. Do not define, override, or
reinterpret official Codex slash commands such as `/status`.

## Command Rules

- Use the project prefix `@` for InventoryFlow commands, for example
  `@start-requirement`.
- Treat a message that starts with a registered project command as an
  instruction, not as natural language.
- Keep command output concise and action-oriented.
- If a command would change files, branches, or remote state, follow the normal
  branch, verification, and approval rules.
- Official Codex slash commands remain owned by Codex and must not be documented
  here as project commands.

## `@start-requirement`

Purpose: start development for a requirement from the conversation box without
manually remembering the branch and startup-context sequence.

Example:

```text
@start-requirement feature=inventory-reservation release=release/0.1.0 requirement="用户可以冻结库存并创建待支付订单"
```

Equivalent multiline form:

```text
@start-requirement
feature: inventory-reservation
release: release/0.1.0
requirement: 用户可以冻结库存并创建待支付订单
```

When the user sends this command:

1. Read `docs/plans/development-progress.md`,
   `docs/harness/requirement-development-command.md`, and
   `docs/harness/git-branching-policy.md`.
2. Parse `feature`, `release`, `requirement`, optional `task`, and optional
   `extra=true`.
3. If required fields are missing, ask a concise clarification before running
   any mutating command.
4. When enough information exists, run
   `harness/startup/start-requirement-development.ps1` with the matching
   parameters.
5. Report the selected task number, feature branch, work branch, requirement
   plan file, and next analysis step.

This command does not commit, push, open an MR, or merge. MR timing remains
based on feature readiness.

## Adding Commands

Add a new command here only when the user should be able to trigger it from the
conversation box. Also update:

- `AGENTS.md`
- `docs/harness/context-map.md`
- `docs/plans/development-progress.md` when the command affects handoff state.

Avoid official Codex slash-command names. Prefer project-prefixed names such as
`@start-requirement`.
