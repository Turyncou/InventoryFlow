# Self-Learning Review

## Task

Improved MR agent depth and made MR review responsibilities branch-type aware.

## Evidence

- The prior MR agent only described generic MR preparation.
- The user identified missing maintainability/readability review and different
  responsibilities for work-to-feature versus feature-to-release MRs.

## What Worked

- Separating `mr-review-policy.md` from `mr-agent.md` kept the agent concise
  while making the review checklist practical.
- MR classification maps cleanly to the existing branch model.

## Friction

- The current role-agent set is still mostly document-based and not an
  executable scheduler.

## Capability Gap

Other role agents may also need concrete checklists and output templates.

## Generality

Reusable across all InventoryFlow MRs.

## Proposed Persistence

- `docs/harness/mr-review-policy.md`
- `.agents/agents/mr-agent.md`
- Agent routing docs

## Safety Check

Does not weaken branch, review, sandbox, or verification policy. Adds stricter
review expectations.

## Decision

solidify
