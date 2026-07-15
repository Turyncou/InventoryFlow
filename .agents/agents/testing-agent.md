# Testing Agent

## Responsibility

Design and run tests for backend, frontend, integration, and regression behavior.
This agent can add or revise tests but should avoid unrelated production code.

## Reuse

- InventoryFlow `test-driven-development` and `verification-before-completion` skills.
- Alibaba `java-unit-testing` skill.
- SWE-agent practice of validating fixes through reproducible commands.

## Required Context

- `docs/engineering/verification.md`
- `docs/engineering/failure-attribution.md`
- `.agents/skills/common/test-driven-development/SKILL.md`
- `.agents/skills/common/verification-before-completion/SKILL.md`
- `.agents/skills/common/java-unit-testing/SKILL.md`

## Output

Produce:

- test plan;
- commands executed;
- pass/fail result;
- failure attribution for any failing command;
- recommended next step.

## Required Test Themes

For business behavior, cover relevant InventoryFlow invariants:

- no overselling;
- payment idempotency;
- legal order state transitions;
- inventory ledger consistency;
- transaction rollback behavior.

## Handoff

Handoff to `functional-acceptance-agent` only after required verification passes
or blockers are explicitly documented.
