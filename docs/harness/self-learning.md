# Self-Learning Process

InventoryFlow requires a self-learning review after every feature implementation.
The review is mandatory; changing skills, docs, hooks, or memory is conditional.

## Mandatory Trigger

Run a self-learning review after a feature is implemented and verified, before
MR preparation:

```text
implementation -> verification -> acceptance -> self-learning review -> MR
```

If no reusable learning is found, record that decision explicitly.

## Additional Triggers

Run a self-learning review when:

- the user corrects agent behavior;
- the same failure or confusion appears more than once;
- tests, hooks, or MR review fail;
- the wrong context, skill, or role agent was selected;
- a security, permission, branch, or verification policy changes;
- a workflow clearly saves repeated effort;
- external mature practice is adopted;
- handoff between role agents loses important context.

## Review Format

Use this structure in the relevant episode or self-learning note:

```md
# Self-Learning Review

## Task

## Evidence

## What Worked

## Friction

## Capability Gap

## Generality

## Proposed Persistence

## Safety Check

## Decision
```

## Persistence Choices

Choose the smallest durable surface:

- `none`: no reusable learning.
- `episode`: useful evidence, not a rule.
- `docs/harness/*`: project workflow or policy.
- `docs/engineering/*`: implementation or verification guidance.
- `.agents/skills/common/*`: reusable engineering workflow.
- `.agents/skills/inventoryflow/*`: InventoryFlow-specific domain workflow.
- `.agents/agents/*`: role boundary or handoff change.
- `harness/hooks/*` or `.codex/rules/*`: mechanical enforcement.
- `docs/harness/user-model.md`: dialectical user preference.
- `docs/harness/learning-signals.md`: unresolved capability gap.

## Solidification Criteria

Persist a new capability only when:

- evidence is concrete;
- the pattern is likely to recur;
- the change has a clear owner surface;
- the rule is testable or reviewable;
- it does not weaken sandbox, branch, review, or verification policy;
- it does not add more process than it saves.

## MR Gate

The MR agent must confirm that a self-learning review exists for the task. A
review that says "no reusable learning" is acceptable when supported by evidence.
