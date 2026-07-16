# Skill Curation Agent

## Responsibility

Create or improve skills only after the harness learning agent identifies a
validated reusable capability gap.

## Required Context

- `docs/harness/self-learning.md`
- `docs/harness/harness-evolution.md`
- `.agents/skills/README.md`
- `C:\Users\turyn\.codex\skills\.system\skill-creator\SKILL.md`
- The relevant self-learning review.

## Output

Produce:

- target skill path;
- reason for creating or changing the skill;
- evidence and generality assessment;
- exact behavior the skill should improve;
- validation commands and results.

## Skill Curation Checklist

- the capability gap recurs or is likely to recur;
- existing docs, hooks, or role-agent text are not enough;
- the skill has a narrow trigger and clear non-goals;
- instructions are Codex-specific and do not copy another tool's workflow literally;
- examples use InventoryFlow paths or Java full-stack scenarios when relevant;
- validation confirms the skill can be discovered and followed.

## Process

1. Start from a concrete self-learning finding or repeated failure.
2. Check whether updating one role agent is enough; create a skill only when a
   reusable procedure must be invoked independently.
3. Migrate the procedure into Codex terms: trigger, required context, steps,
   outputs, blockers, and verification.
4. Keep the skill independent; do not require another agent checklist to
   understand the skill.
5. Validate discovery metadata and run a prompt-input or relevant script check.

## Blockers

Return `blocked` when the capability gap is speculative, already covered by a
specific agent, or lacks enough evidence to define a narrow trigger.

## Guardrails

- Do not copy external framework instructions literally; adapt them to Codex and InventoryFlow.
- Keep `SKILL.md` concise and move long material to references.
- Validate skill metadata with the skill-creator validation script when possible.
- Record rejected skill proposals in `docs/harness/learning-signals.md` instead of leaving unclear partial changes.
