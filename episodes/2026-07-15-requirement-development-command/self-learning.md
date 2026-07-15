# Self-Learning

## Trigger

The user requested a fixed command for starting development of a requirement.

## Decision

`solidify`

## Capability Gap

The harness had startup context collection, but no command that turned a
requirement into the standard branch, planning, and context workflow.

## Persisted Capability

- A requirement start script.
- A durable command document.
- A plan-layer folder for generated requirement starts.
- Navigation entries in AGENTS and context map.

## Future Improvement Rule

If future requirement starts repeatedly need more inputs, add parameters to the
script and update `docs/harness/requirement-development-command.md` in the same
task.

## User Correction

The user clarified that a task number belongs to a feature, not an individual
work branch or push. All work branches under the feature must reuse the same
task number, with at most one extra work branch using the `-extra` suffix.

The user also clarified that a conversation ending is not an MR trigger. MR
preparation and merge recommendation are allowed only when the feature slice is
implemented, verified, accepted, and self-learning evidence exists.

The user requested a persistent progress document for seamless handoff across
new conversations. New sessions must read `docs/plans/development-progress.md`
after `AGENTS.md` before planning or editing.

The user clarified that "command" meant a user command typed in the Codex
conversation box, but `/status` was only an official Codex example and must not
be changed by the project harness. Project-owned conversation commands now use
the `@` prefix, with `@start-requirement` as the requirement development entry.

Future command design must first distinguish examples from intended command
names, then avoid official Codex slash-command names unless Codex provides a
verified project command API.

The user then clarified that startup context collection should not be a
conversation command at all. It must happen automatically when Codex starts in
the InventoryFlow project folder, and it must be project-scoped so other Codex
sessions are unaffected. The harness now uses a repository `.codex/hooks.json`
`SessionStart` hook for this startup behavior.

The user further clarified the execution boundary: the hook should not scan for
the model or inject captured scan output. The hook should install a first-turn
instruction, and the model must actively run the project scan before handling
the user's first request.

The user clarified that starting requirement development should not require the
user to name feature or release branches. The framework should infer those from
current repository state, reuse an unfinished similar feature when appropriate,
and only create a new feature from the current/latest release when no existing
feature matches.

The user requested Superpower skills be placed into each development stage.
The durable capability is now a stage map that keeps InventoryFlow role agents
as owners while applying Superpower skills as engineering discipline for
brainstorming, planning, TDD, verification, review, and branch completion.
