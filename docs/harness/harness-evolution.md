# Harness Evolution Process

This process lets the InventoryFlow harness grow from evidence instead of ad hoc prompt edits.

The reference idea is agent self-improvement through persistent skills and reviewed workflow changes. The source article supplied by the user is Claude Code oriented; this repository adapts the pattern to Codex surfaces:

- `AGENTS.md` for navigation and authority.
- `.agents/skills/` for reusable agent workflows.
- `.codex/config.toml` and `.codex/rules/default.rules` for Codex runtime policy.
- `docs/harness/` for durable process rules.
- `docs/stable/`, `docs/standards/`, `docs/design/`, and `docs/plans/` for
  layered project documentation.
- `episodes/` for evidence and learning signals.

## Growth Signals

Consider a harness improvement when an episode shows:

- A user correction that reveals missing agent behavior, weak workflow rules, or
  shallow self-learning.
- Repeated context lookup mistakes.
- Missing domain, verification, or failure-attribution guidance.
- A test or review failure caused by weak harness instructions.
- A useful manual workaround that should become a skill or rule.
- A new project policy, branch rule, or verification gate.

Every completed feature must also run the self-learning review defined in
`docs/harness/self-learning.md`. This review may decide that no durable harness
change is needed, but the decision must be explicit before MR preparation.

When the trigger is a user correction, the harness must attempt to convert the
correction into durable capability in the same task: update the responsible
agent, skill, doc, hook, rule, or user model. If the durable surface is unclear,
create an open learning signal instead of ending with only an episode note.

Do not change the harness for one-off preferences, formatting-only edits, or failures caused by ignoring existing guidance.

## Change Proposal

Before changing harness behavior, create or update an episode and record:

- Signal: what happened and where the evidence is.
- Failure attribution: what the harness failed to prevent.
- Capability to solidify: what future behavior should improve.
- Proposed change: doc, skill, rule, script, or context-map update.
- Expected benefit: what future agent behavior should improve.
- Risk: overfitting, weaker safety, stale guidance, or extra process cost.
- Verification: how the change will be checked.

For larger changes, add a short proposal under:

```text
docs/harness/proposals/YYYY-MM-DD-short-name.md
```

## Experiment

Make harness changes on a `work/*` branch following `docs/harness/git-branching-policy.md`.

Prefer the smallest durable surface:

- Update `docs/harness/context-map.md` when routing is unclear.
- Update `docs/stable/*` when architecture, module boundaries, data flow, or
  domain truth is missing.
- Update `docs/standards/*` when implementation, verification, security,
  branch, review, or harness rules are missing.
- Update `docs/design/*` when feature design, progress, implementation result,
  acceptance result, or release status changes.
- Update `docs/plans/*` when current iteration, backlog, TODO, or analyzed
  requirement planning changes.
- Legacy `docs/domain/*`, `docs/engineering/*`, and `docs/harness/*` files may
  remain as compatibility entry points until migrated.
- Add or revise `.agents/skills/*` when repeated workflow steps should become reusable.
- Update `.codex/rules/default.rules` only for command permissions or denials.
- Update `AGENTS.md` only for navigation, authority, or critical entry points.

## Verification Gates

A harness change is not ready until it passes the relevant checks:

- Readback: inspect every changed harness file.
- Routing check: confirm `AGENTS.md` and `docs/harness/context-map.md` point to the right source.
- Codex check: run `codex debug prompt-input "<purpose>"` when Codex configuration, skills, or rules change.
- Replay check: compare the new rule against at least one prior episode or expected future scenario.
- Safety check: confirm the change does not weaken sandbox, branch, verification, or authority rules.

If the change affects Java behavior, also run the verification commands in `docs/engineering/verification.md`.

## Review And Promotion

Open an MR from `work/*` to the matching `feature/*`.

Use a review skill or review agent to check:

- The change is evidence-backed.
- The chosen surface is the smallest adequate surface.
- The wording is actionable for Codex.
- The change does not conflict with higher-authority files.
- Verification evidence is recorded.

After review passes, merge through the feature and release flow. Only the user may approve release-to-master.

## Retiring Harness Rules

Remove or revise harness rules when they become stale, harmful, or redundant.

Retirement requires the same evidence loop:

- Identify the stale rule and affected episodes or failures.
- Explain the replacement or why no replacement is needed.
- Update all navigation entries that referenced the old rule.
- Record verification and remaining risk.

## Codex Adaptation Notes

Claude Code examples should not be copied literally. Translate them through this map:

| Claude-oriented idea | InventoryFlow Codex surface |
| --- | --- |
| `CLAUDE.md` project memory | `AGENTS.md` plus routed docs |
| Slash commands or Claude hooks | `.agents/skills/` or `.codex/rules/default.rules` |
| Claude subagent review | Codex review skill, review agent, or MR review command |
| Persistent learning | Compact episodes plus promoted docs/skills |
| Tool permission changes | `.codex/config.toml` and `.codex/rules/default.rules` |

