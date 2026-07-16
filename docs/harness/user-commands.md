# User Conversation Commands

This file defines project-level conversation shortcuts for InventoryFlow.

These commands are handled by the agent through project instructions. They are
not Codex CLI native slash-command registrations. Do not define, override, or
reinterpret official Codex slash commands such as `/status`.

For command-like workflows that should be discoverable by Codex, prefer
repository-level skills under `.agents/skills/`. Skills are the project-level
command surface; `@` shortcuts are compatibility affordances.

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

## Preferred Repository Skill Entry

Use `$start-requirement-development <requirement>` when you want Codex to start
a requirement through a discoverable repository-level skill.

`@start-requirement` remains a project conversation shortcut for the same
workflow. It is not a Codex native slash command and will not appear in the `/`
command menu.

## Development Control Skills

Use these repository-level skills as the primary project controls:

```text
$explore-and-start-development
$continue-project-work
```

`$explore-and-start-development` is intentionally parameterless. It reads the
authoritative project goal from `docs/stable/project-direction.md`, examines
the current implementation progress, capability catalog, and unfinished work,
discovers and records all valuable requirement candidates, including newly
identified candidates not already present in the catalog, then starts the most
mature next work item.
`adopt`, `defer`, `reject`, and `needs-research` describe lifecycle state; they
do not form a closed list of what the agent may discover.

`$continue-project-work` resumes the existing unfinished feature at its
earliest incomplete stage. It does not create a new feature when no unfinished
work exists.

These are skills, not native slash commands. They must not change or replace
official Codex commands such as `/status`.

## Project Goal Updates

The durable goal is maintained in `docs/stable/project-direction.md`. The user
may edit that file directly. The user may also say in the conversation that
the project direction should be changed; the agent must identify the intended
stable-layer edits, apply them through a normal work branch, and report the
result before exploration uses the new goal. A normal feature request does not
implicitly change the project direction.

## `@start-requirement`

Purpose: start development for a requirement from the conversation box without
manually remembering the branch and startup-context sequence. Prefer the skill
entry for future use.

Example:

```text
@start-requirement 用户可以冻结库存并创建待支付订单
```

Equivalent multiline form:

```text
@start-requirement
requirement: 用户可以冻结库存并创建待支付订单
```

When the user sends this command:

1. Read `docs/plans/development-progress.md`,
   `docs/harness/requirement-development-command.md`, and
   `docs/harness/git-branching-policy.md`.
2. Treat all text after the command as the requirement description unless a
   multiline `requirement:` field is present.
3. Scan current branches, release branches, existing feature branches, and
   requirement plans.
4. If an existing unmerged feature branch appears to represent the same or very
   similar feature, reuse that feature and create or switch to its work branch.
5. Otherwise choose the current or latest release branch, creating a release
   branch from `main` or `master` only when no release branch exists, then
   create a new feature branch and work branch.
6. Infer a stable English feature slug from the requirement. Ask a concise
   clarification only when multiple existing features are plausible or the
   release choice is unsafe.
7. Run `harness/startup/start-requirement-development.ps1` with the inferred
   parameters.
8. Report the selected task number, feature branch, work branch, requirement
   plan file, and next analysis step.
9. Continue through the stage map in
   `docs/harness/superpower-skill-integration.md`, beginning with requirement
   analysis and the appropriate Superpower skill.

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

For command-like workflows that should be discoverable by Codex skill lookup,
create or update a repository-level skill under `.agents/skills/` instead of
trying to register a native slash command.
