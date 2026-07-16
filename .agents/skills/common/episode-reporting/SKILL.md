---
name: episode-reporting
description: Use when deciding whether work should persist an episode record, especially for feature changes, behavior changes, bug fixes, verification evidence, or harness workflow changes.
---

# Episode Reporting

Persist an episode only when the work creates lasting product or harness value. Do not write episodes for every small edit.

## Persist An Episode When

- Adding a new feature or API behavior.
- Changing business behavior, invariants, state transitions, or verification rules.
- Fixing a bug that required diagnosis or regression testing.
- Changing harness workflow, context routing, skill behavior, or episode structure.
- Running a meaningful experiment whose result should be auditable later.
- Making a decision that future agents need to understand.

## Do Not Persist An Episode For

- Typo fixes.
- Formatting-only changes.
- Small wording edits that do not change meaning.
- Direct answers with no repository state change.
- Minor documentation reorganization where the final response is enough.
- Mechanical file moves with no behavior or harness-policy change.

## Steps

1. Read `docs/harness/episode-format.md`.
2. Decide whether the work crosses the persistence threshold.
3. If yes, create `episodes/YYYY-MM-DD-short-task-name/`.
4. Record concise decision-grade context, actions, verification, and final report.
5. Include failure attribution when debugging or verification fails.

## Compression Rules

- Prefer summaries and file references over pasted content.
- Keep command output to exit code plus the few lines needed to prove the result.
- Record RAG/MCP context as query text and chunk/file references, not full chunks.
- Record changed files as paths plus purpose, not full diffs.
- Keep each episode file short; split only when the content is genuinely useful later.
- Do not duplicate information already present in docs, tests, commits, or source files.

## When To Skip

When skipping, do not create placeholder episode files. State briefly in the final response why no episode was created, for example:

```text
No episode was created because this was a wording-only documentation adjustment.
```
