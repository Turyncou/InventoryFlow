# Episode Format

An episode records a meaningful agent run. It provides evidence for how the harness shaped the result.

Episodes are not required for every edit. Persist them only when the work creates lasting product or harness value.

Episodes should be compact. They are audit breadcrumbs, not full transcripts.

## Persistence Threshold

Create an episode when the task involves:

- New feature or API behavior.
- Business behavior, invariant, state machine, or verification rule changes.
- Bug fixes that required diagnosis, regression tests, or failure attribution.
- Harness workflow, context routing, skill, or episode structure changes.
- Meaningful experiments whose result should be auditable later.
- Decisions future agents need to understand.

Do not create an episode for:

- Typo fixes.
- Formatting-only changes.
- Small wording edits that do not change meaning.
- Direct answers with no repository state change.
- Mechanical cleanup that is fully explained by the final response.
- Codex, hook, shell, or local tooling runtime fixes that do not change project behavior, safety policy, branch workflow, or verification requirements.

When the threshold is met, create episodes under:

```text
episodes/YYYY-MM-DD-short-task-name/
```

## Required Files

```text
task.md
context.md
plan.md
actions.md
verification.md
self-learning.md      # required for feature implementation episodes; includes pool audit
final-report.md
```

Keep each file concise. Prefer links, paths, command names, exit codes, and short summaries over copied logs or long pasted context.

## `task.md`

Record:

- User request.
- Acceptance criteria.
- Explicit non-goals.

Do not copy a long conversation. Summarize the decision-grade request.

## `context.md`

Record:

- Documents read.
- RAG/MCP query text and selected chunk/file references, if used.
- One-line reason each context source mattered.

Do not paste full retrieved chunks unless the exact text is the decision being preserved.

## `plan.md`

Record:

- Implementation or documentation plan.
- Files expected to change.
- Tests or verification commands expected.

Use short checklist bullets. Do not preserve abandoned alternatives unless they explain a later decision.

## `actions.md`

Record:

- Files changed.
- Commands run.
- Important decisions.

Use path plus purpose. Do not paste full diffs.

## `self-learning.md`

Feature implementation episodes must include a capability-pool audit with a
`keep`, `merge`, `refine`, `retire`, or `signal` result for affected durable
skills, agents, docs, hooks, or user-model entries.

## `verification.md`

Record:

- Verification commands.
- Exit codes.
- Key output lines only.
- Any skipped verification and why.

Do not paste full test logs. Keep the smallest output that proves pass/fail/blocker.

## `final-report.md`

Use this structure:

```md
# Final Report

## Task

## Context Used

## Files Changed

## Verification

## Failure Attribution

## Remaining Risks
```

Keep the final report to a short summary. Put details in the specific episode files only if they will help a future debugging or design decision.

When skipping an episode, do not create placeholder files. Mention the reason in the final response.
