# Superpower Skill Integration

This document maps Superpower skills into the InventoryFlow feature workflow.
Role agents own responsibility boundaries; Superpower skills provide execution
discipline inside those boundaries.

## Trigger

After `$start-requirement-development <requirement>` or the compatible
`@start-requirement <requirement>` shortcut creates or selects the feature/work
branch, use this sequence before coding:

```text
startup scan -> requirement analysis -> design -> plan -> implementation -> testing -> acceptance -> self-learning -> MR
```

## Stage Map

| Stage | Project agent | Superpower skill | Rule |
| --- | --- | --- | --- |
| Requirement intake | `requirements-analysis-agent` | `superpowers:brainstorming` | Use for product behavior, behavior changes, or unclear success criteria. Clarify scope and acceptance before implementation. |
| Design approval | `requirements-analysis-agent` | `superpowers:brainstorming` | Present a concise design and get user approval before code-changing work. Store project docs under `docs/design/` or `docs/plans/`, not `docs/superpowers/`, unless the user explicitly asks otherwise. |
| Implementation planning | `implementation-agent` | `superpowers:writing-plans` | Use after approved requirements/design and before touching Java or shared workflow code. Plans must be task-sized and TDD-oriented. |
| Development execution | `implementation-agent` | `superpowers:test-driven-development` | For new behavior, bug fixes, refactors, and behavior changes: write a failing test first, then minimal implementation. |
| Complex execution | selected role agent | `superpowers:subagent-driven-development` or `superpowers:executing-plans` | Use for multi-step plans. Prefer subagent-driven development when tasks can be independently reviewed. |
| Debugging | `bugfix-agent` | `superpowers:systematic-debugging` | Reproduce first, identify root cause, add regression evidence, then fix. |
| Verification | `testing-agent` | `superpowers:verification-before-completion` | Before claiming completion, committing, pushing, or MR readiness, run fresh verification and read the output. |
| Review | `mr-agent` | `superpowers:requesting-code-review` | Use before promotion from `work/*` or `bugfix/*` into `feature/*`, and before release-impact review. |
| Review response | implementation or bugfix agent | `superpowers:receiving-code-review` | Treat findings technically; fix Critical and Important issues before proceeding unless rejected with evidence. |
| Branch completion | `mr-agent` | `superpowers:finishing-a-development-branch` | Use only after implementation, verification, acceptance, and self-learning are complete. |

## Adaptation Rules

- Do not let Superpower default file paths override InventoryFlow's document
  layers. Use `docs/design/` for feature design and implementation results,
  `docs/plans/` for current plans and analyzed requirements, and `episodes/`
  for evidence.
- Do not use Superpower workflows to bypass InventoryFlow branch, review,
  self-learning, or MR rules.
- If a Superpower skill requires user approval before coding, honor that gate
  unless the user explicitly instructs otherwise for this task.
- If a Superpower skill conflicts with a higher-authority InventoryFlow rule,
  follow `AGENTS.md` and make the conflict explicit.

## Minimal Path For Small Changes

For small but behavior-changing work:

1. Use `superpowers:brainstorming` briefly to confirm acceptance criteria.
2. Use `superpowers:test-driven-development` for the behavior change.
3. Use `superpowers:verification-before-completion` before reporting or
   committing.
4. Run self-learning only when the work is a feature implementation, user
   correction, or meets the episode threshold.

## MR Gate

The MR agent should confirm the relevant Superpower evidence exists:

- approved requirement/design or documented reason it was unnecessary;
- TDD or explicit user-approved exception;
- fresh verification output;
- code review findings and responses;
- self-learning review for feature work.
