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

## Guardrails

- Do not copy external framework instructions literally; adapt them to Codex and InventoryFlow.
- Keep `SKILL.md` concise and move long material to references.
- Validate skill metadata with the skill-creator validation script when possible.
- Record rejected skill proposals in `docs/harness/learning-signals.md` instead of leaving unclear partial changes.
