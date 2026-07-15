# User Conversation Commands

This file defines project-level commands that users may type directly in a
Codex conversation.

These commands are handled by the agent through project instructions. They are
not Codex CLI native slash-command registrations unless Codex later exposes a
verified project command API.

## Command Rules

- Treat an exact command message as an instruction, not as natural language.
- Keep command output concise and action-oriented.
- Do not make repository changes for read-only commands.
- If a command would change files, branches, or remote state, follow the normal
  branch, verification, and approval rules.

## `/status`

Purpose: show the current development state so a user or a new conversation can
resume work quickly.

When the user sends:

```text
/status
```

Do this:

1. Read `docs/plans/development-progress.md`.
2. Run `git status --short --branch`.
3. Run `git log --oneline -5`.
4. Report:
   - active feature and work branch;
   - current Git state;
   - latest commits;
   - open items and MR readiness from the progress document;
   - whether the next step is continue work, verify, update progress, or prepare
     MR evidence.

Do not open an MR, merge, commit, or push as part of `/status`.

## `/progress`

Purpose: alias of `/status`.

Follow the same behavior as `/status`.

## Adding Commands

Add a new command here only when the user should be able to trigger it from the
conversation box. Also update:

- `AGENTS.md`
- `docs/harness/context-map.md`
- `docs/plans/development-progress.md` when the command affects handoff state.

For command names, prefer short lower-case slash commands such as `/status`.
