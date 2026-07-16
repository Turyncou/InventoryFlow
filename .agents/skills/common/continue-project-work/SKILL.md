---
name: continue-project-work
description: Use when the user wants to resume unfinished InventoryFlow work from the last session, branch, requirement plan, test result, acceptance stage, or MR stage.
---

# Continue Project Work

Use this as the project-level entry for resuming existing work. It does not
perform new roadmap discovery and does not invent a new feature when no
unfinished work exists.

## Required Reads

Read `AGENTS.md`, `docs/plans/development-progress.md`,
`docs/stable/project-capability-catalog.md`,
`docs/harness/context-map.md`, and all requirement or episode files named by
the current progress handoff. Then inspect Git status, current branch,
unfinished local/remote branches, and the latest relevant commits.

## Resume Decision

Select the earliest incomplete stage for the current feature:

| Evidence | Resume at |
| --- | --- |
| No requirement plan or acceptance criteria | requirements analysis |
| Criteria exist but design/plan is missing | design and implementation plan |
| Work branch has incomplete code | implementation |
| Code exists but verification is missing or failing | testing or bugfix |
| Tests pass but acceptance is missing | functional or UI acceptance |
| Acceptance passes but learning or review is missing | self-learning or MR |
| Feature merged to release | mark progress complete and select no work |

## Workflow

1. Preserve user changes. Do not reset, clean, or overwrite unrelated dirty
   files.
2. Reuse the owning feature and task number. Never create `work` from `work`,
   and never create a second feature for the same function.
3. Continue the selected stage using the mapped role agent and Superpower
   skill. Keep independent slices parallel only when dependency analysis allows
   it; otherwise work serially.
4. Run the relevant verification before advancing the stage. Attribute
   failures before fixing them.
5. Update progress, capability status, requirement evidence, and episode files
   as the stage changes.
6. Commit and push only on permitted branches using the required commit format.
   Merge and delete branches only after the MR gates pass.

## Stop Conditions

Stop and report when there is no unfinished work, multiple unrelated active
features with no safe selection, an invariant conflict, missing user decision,
or a protected-branch operation would be required.

## Output

Report the resumed task, branch, stage, evidence read, actions taken, checks
run, blockers, and next gate.
