# Self-Learning Review

## Task

Deepened role agents with practical checklists and external mature practices.

## Evidence

- User asked to improve the remaining agents with mature techniques from the
  network.
- Existing role agents were concise but did not consistently define checklists,
  blockers, or evidence requirements.

## What Worked

- A shared depth policy avoided duplicating severity and evidence rules in every
  agent.
- Agent-specific checklists kept each role focused.

## Friction

- External practices are framework-agnostic or tool-specific, so they needed
  adaptation to Codex and InventoryFlow instead of direct copying.

## Capability Gap

Future work may convert some checklists into executable scripts or Codex skills
when repeated use shows enough value.

## Generality

Reusable across all InventoryFlow feature work.

## Proposed Persistence

- `docs/harness/agent-depth-policy.md`
- Updated role-agent files
- Updated routing docs

## Safety Check

Does not weaken branch, review, sandbox, or verification policy. Adds clearer
blocker and evidence requirements.

## Decision

solidify
