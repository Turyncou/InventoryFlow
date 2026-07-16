# Self-Learning Review

## Task

Implemented the self-learning framework itself.

## Evidence

- User required self-learning after every completed feature.
- Existing harness already had episodes, skills, role agents, and MR flow but no mandatory learning gate.

## What Worked

- Existing role-agent model provided a natural insertion point before MR.
- Existing episode format provided durable evidence storage.
- Clarifying branch responsibilities worked better than encoding the policy as
  only a list of forbidden actions.

## Friction

- Prior branch work had stacked `work/*` branches, which motivated the user to clarify branch semantics.

## Capability Gap

The harness lacked a mandatory feature-completion reflection step and did not distinguish learning signals, user preferences, and skill-curation proposals.

## Generality

Project-level harness capability, reusable across InventoryFlow feature work.

## Proposed Persistence

- `docs/harness/self-learning.md`
- `docs/harness/learning-signals.md`
- `docs/harness/user-model.md`
- `.agents/agents/harness-learning-agent.md`
- `.agents/agents/skill-curation-agent.md`
- MR and acceptance agent handoff updates.
- `docs/harness/git-branching-policy.md`
- `harness/hooks/inventoryflow-checks.ps1`

## Safety Check

Does not weaken sandbox, branch, review, or verification policy. Adds a required MR precondition and clarifies that development branches must originate from feature branches.

## Decision

solidify. Branch responsibilities are documented as the source of truth, with
hook checks kept as mechanical support.
