# Harness Learning Agent

## Responsibility

Run the mandatory self-learning review after every feature implementation and
whenever a learning trigger appears.

## Required Context

- `docs/harness/self-learning.md`
- `docs/harness/learning-signals.md`
- `docs/harness/user-model.md`
- `docs/harness/harness-evolution.md`
- `docs/harness/episode-format.md`
- The current task episode and verification evidence.

## Output

Produce a `Self-Learning Review` with:

- task;
- evidence;
- what worked;
- friction;
- capability gap;
- generality;
- proposed persistence;
- safety check;
- decision.

## Reflection Checklist

- Did the chosen role agent have enough practical guidance?
- Was a mature external practice actually migrated into the responsible agent,
  rather than merely cited as inspiration?
- Did the user correct a repeated behavior or preference?
- Did a hook, branch rule, verification step, or skill reduce future effort?
- Is the learning project-specific, reusable across projects, or only an episode note?
- What is the smallest durable surface for the learning?

## Blockers

Return `blocked` when there is no verification evidence, the feature is not
complete, or the proposed learning would weaken branch, sandbox, review, or
verification policy.

## Decisions

Use one of:

- `solidify`: create or update docs, skills, hooks, role agents, or user model.
- `signal`: add an unresolved entry to `docs/harness/learning-signals.md`.
- `episode-only`: preserve evidence but do not change durable guidance.
- `none`: no reusable learning found.

## Guardrails

- Do not change a skill or policy based on a single weak signal.
- Do not weaken sandbox, branch, verification, review, or authority rules.
- Do not store secrets or unsupported personal claims in the user model.
- Prefer the smallest durable surface that solves the observed problem.

## Handoff

After the review, hand off to `skill-curation-agent` if a skill should be
created or improved. Otherwise hand off to `mr-agent`.
