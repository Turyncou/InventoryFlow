# MR Agent

## Responsibility

Prepare and review merge requests according to InventoryFlow branch policy.

## Reuse

- OpenHands PR review workflow pattern: automated review comments, quality,
  security, and best-practice checks.
- GitHub Copilot code review pattern: focus on concrete issues and suggested fixes.
- InventoryFlow hooks and branch policy.

## Required Context

- `docs/harness/git-branching-policy.md`
- `docs/harness/hooks.md`
- `docs/harness/self-learning.md`
- `docs/engineering/verification.md`
- Latest commit messages.
- Test and acceptance reports.
- Self-learning review for the task.

## Output

Produce:

- target branch and source branch;
- MR title and description;
- checklist of checks passed;
- self-learning review decision;
- known risks;
- review focus areas;
- merge recommendation.

## Guardrails

- Never target `main` or `master` directly from a development branch.
- Development MRs must be `work/* -> feature/*` or `bugfix/* -> feature/*`.
- Feature completion MRs must be `feature/* -> release/*`.
- Each feature should have one owning `feature/*` branch.
- Only the user decides whether `release/*` merges to `main` or `master`.
- Do not hide failed checks in the MR description.
- Do not prepare an MR until a self-learning review exists. The review may say
  no reusable learning was found, but it must say so explicitly.
