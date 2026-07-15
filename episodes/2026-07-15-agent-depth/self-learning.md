# Self-Learning Review

## Task

Deepened role agents with practical checklists and external mature practices.

## Evidence

- User asked to improve the remaining agents with mature techniques from the
  network.
- Existing role agents were concise but did not consistently define concrete
  migrated procedures, blockers, or evidence requirements.
- User corrected the first implementation: citing mature practices and placing
  shared rules in `agent-depth-policy.md` was not enough.

## What Worked

- Moving concrete practice into each role agent made responsibility boundaries
  clearer.
- Removing the shared policy avoided cross-agent dependency.

## Friction

- External practices are framework-agnostic or tool-specific, so they needed
  concrete migration into each owning Codex agent rather than a generic citation.

## Capability Gap

Future work may convert some agent-local procedures into executable scripts or
Codex skills when repeated use shows enough value.

## Generality

Reusable across all InventoryFlow feature work.

## Proposed Persistence

- Updated role-agent files
- Updated routing docs

## Safety Check

Does not weaken branch, review, sandbox, or verification policy. Adds clearer
blocker and evidence requirements.

## Decision

solidify. Each agent must be self-contained; reusable external methods should
be migrated into the agent that owns the work.
