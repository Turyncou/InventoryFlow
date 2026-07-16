---
name: explore-and-start-development
description: Use without arguments when InventoryFlow should research and start the next valuable requirement from the persisted project direction.
---

# Explore And Start Development

Use this as the project-level entry for goal-driven roadmap discovery followed
by implementation. It is a Codex repository skill, not a native slash command.
The skill takes no argument. The project goal is read from
`docs/stable/project-direction.md`, which is the single durable source of
truth for the direction used by exploration.

## Required Reads

Read `AGENTS.md`, `docs/plans/development-progress.md`,
`docs/stable/project-capability-catalog.md`,
`docs/stable/project-direction.md`,
`.agents/agents/goal-oriented-requirements-exploration-agent.md`,
`.agents/skills/common/start-requirement-development/SKILL.md`, and
`docs/harness/superpower-skill-integration.md`.

## Workflow

1. Refresh startup context and read the persisted project direction. Inspect
   the current release, active branches, capability catalog, unfinished
   requirement plans, and current code/tests.
2. Run the goal-oriented requirements exploration agent with the persisted
   project direction and the current project capability catalog. It must inspect what is already
   implemented, what remains incomplete, and what new valuable capabilities
   follow from that state. It may create new requirement candidates; the
   existing catalog is context, not a closed list.
3. Record every valuable candidate and classify its current lifecycle as
   `adopt`, `defer`, `reject`, or `needs-research`. These labels do not restrict
   discovery. Select the highest-value candidate that is implementation-ready;
   if the best candidate needs research, start that research as the next work
   item instead of silently discarding it. If multiple candidates are equally
   important but have dependencies, choose the prerequisite; otherwise choose
   the smallest independently verifiable candidate.
4. Invoke `$start-requirement-development` for the selected candidate. Let the
   model infer or reuse the release, feature, work branch, task number, and
   feature name.
5. Continue through requirements analysis, design, implementation planning,
   TDD implementation, testing, functional/UI acceptance, self-learning, and
   MR review. Start implementation automatically once criteria are testable;
   stop only for a blocking conflict, unsafe branch decision, or required user
   decision.
6. Update the capability catalog when the candidate becomes in-progress and
   again when it is deferred, rejected, or implemented.

## Goal Updates

The user may update the goal in either of two ways:

- edit `docs/stable/project-direction.md` directly and then invoke this skill;
- state clearly in the conversation that the InventoryFlow project direction
  should change. The agent must propose the exact durable-document change,
  apply it on the normal work branch after confirmation, and keep the business
  scope, reliability goals, and scope boundary coherent.

Do not treat a one-off requirement as a project-goal update. A goal change is a
durable stable-layer change and must be recorded in the normal release flow.

## Guardrails

- Do not silently discard a candidate marked `defer` or `needs-research`; keep
  it in the catalog with its reason and next research condition. Do not begin
  product implementation for `reject` candidates.
- Do not calculate current InventoryFlow commercial revenue or ROI.
- Do not push to `main` or `master`.
- Do not open an MR merely because the command ended; use feature readiness.
- Preserve independent agent boundaries and pass artifacts through files and
  explicit handoff summaries.

## Output

Report the loaded project direction, research decision, selected requirement,
task number, branches, plan file, current stage, and the next verification
gate.
