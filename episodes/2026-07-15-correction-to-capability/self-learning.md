# Self-Learning Review

## Task

Corrected the self-learning mechanism itself.

## Evidence

- User pointed out that self-learning had not effectively improved the
  framework after an error was identified.
- Existing self-learning docs required a review but did not require capability
  extraction and durable persistence after user corrections.

## Failure Attribution

The harness treated user correction as a trigger to review, but not as a
high-confidence signal requiring framework improvement. The responsible surface
was `docs/harness/self-learning.md` and `.agents/agents/harness-learning-agent.md`.

## Capability Gap

The harness lacked a correction-to-capability loop.

## Capability To Solidify

When a user corrects agent behavior, the harness must identify the reusable
capability, persist it to the owning surface, and replay the scenario.

## Generality

Applies to all future user corrections.

## Proposed Persistence

- `docs/harness/self-learning.md`
- `.agents/agents/harness-learning-agent.md`
- `docs/harness/harness-evolution.md`
- `docs/harness/learning-signals.md`

## Replay Check

For the prior shallow agent-reuse correction, the new process would require:
failure attribution, capability extraction, an agent/file patch, and a replay
statement before MR preparation.

## Safety Check

Does not weaken branch, review, sandbox, or verification policy.

## Decision

solidify
