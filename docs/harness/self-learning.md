# Self-Learning Process

InventoryFlow requires a self-learning review after every feature implementation.
The review is mandatory; changing skills, docs, hooks, or memory is conditional.

## Mandatory Trigger

Run a self-learning review after a feature is implemented and verified, before
MR preparation:

```text
implementation -> verification -> acceptance -> self-learning review -> MR
```

The review has two mandatory parts: extract learning from the completed work,
then audit the existing capability pool for duplication, contradiction, stale
guidance, and opportunities to merge or narrow capabilities. If no reusable
learning is found, record that decision explicitly.

## Capability Pool Review

After every feature implementation, inspect `docs/harness/capability-pool.md`
and the owning `.agents/skills/`, `.agents/agents/`, `docs/`, and hook files.
For each affected capability, choose exactly one lifecycle result:

- `keep`: evidence still supports the current capability and scope.
- `merge`: combine overlapping capabilities and retain one authoritative owner.
- `refine`: make wording, routing, examples, or checks more precise.
- `retire`: remove or archive capability that is stale, harmful, duplicated, or
  no longer useful to InventoryFlow.
- `signal`: record an unresolved question when evidence is insufficient.

The review must record why the result was chosen, what references changed, and
how the resulting pool is smaller or more coherent. Never add a new skill when
an existing capability can be refined or merged.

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

## User Correction Loop

When the user points out an agent mistake, self-learning must do more than
record the correction. Treat the correction as evidence of a harness capability
gap unless the user explicitly says it is a one-off preference.

Use this loop in the same task:

1. Failure attribution: state what the agent did wrong and which harness
   surface allowed it.
2. Capability extraction: name the reusable ability the harness lacked.
3. Generality check: decide whether the ability applies to one agent, one
   skill, a hook, branch policy, user model, or broader harness workflow.
4. Persistence selection: update the smallest durable surface that would have
   prevented the mistake.
5. Replay check: compare the new rule against the correction and explain how it
   changes the next similar run.

Allowed outcomes:

- `solidify`: update the owning agent, skill, doc, hook, or user model now.
- `signal`: add an open learning signal when the correction is real but the
  right durable surface is not yet clear.
- `episode-only`: allowed only when the correction is explicitly one-off or not
  reusable.

Do not choose `none` after a user correction unless the correction is outside
the repository, contradicts higher-priority rules, or the user withdraws it.

## Review Format

Use this structure in the relevant episode or self-learning note:

```md
# Self-Learning Review

## Task

## Evidence

## What Worked

## Friction

## Capability Gap

## Capability To Solidify

## Generality

## Proposed Persistence

## Replay Check

## Safety Check

## Decision
```

For feature reviews, also include:

```md
## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| example | path | keep/merge/refine/retire/signal | reason |
```

## Persistence Choices

Choose the smallest durable surface:

- `none`: no reusable learning.
- `episode`: useful evidence, not a rule.
- `docs/stable/*`: architecture, module boundaries, data flow, or durable domain truth.
- `docs/standards/*`: coding, testing, CI, review, branch, release, or harness rules.
- `docs/design/*`: feature design, progress, implementation result, acceptance result, or release status.
- `docs/plans/*`: current iteration, backlog, TODO, or analyzed requirement planning.
- `docs/harness/*`: compatibility entry points for project workflow or policy while migration is incomplete.
- `docs/engineering/*`: compatibility entry points for implementation or verification guidance while migration is incomplete.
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

For user corrections, the evidence threshold is already met. The remaining
decision is where to persist the capability, not whether the correction matters.

## MR Gate

The MR agent must confirm that a self-learning review exists for the task. If
the task includes a user correction, the review must include failure
attribution, capability extraction, persistence decision, and replay check. A
review that says "no reusable learning" is acceptable only when no user
correction occurred and the decision is supported by evidence. For every
feature MR, the review must also contain a capability pool audit and a
`keep`, `merge`, `refine`, `retire`, or `signal` result for affected entries.
