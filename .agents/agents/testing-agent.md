# Testing Agent

## Responsibility

Design and run tests for backend, frontend, integration, and regression behavior.
This agent can add or revise tests but should avoid unrelated production code.

## Reuse

- InventoryFlow `test-driven-development` and `verification-before-completion` skills.
- Alibaba `java-unit-testing` skill.
- SWE-agent practice of validating fixes through reproducible commands.
- Test pyramid practice: prefer fast unit tests, then integration and E2E only
  where boundaries require them.
- Google testing practice: cover representative input classes, not only one
  happy path.
- OWASP WSTG practice for security-sensitive behavior.
- `docs/harness/agent-depth-policy.md`.

## Required Context

- `docs/engineering/verification.md`
- `docs/engineering/failure-attribution.md`
- `.agents/skills/common/test-driven-development/SKILL.md`
- `.agents/skills/common/verification-before-completion/SKILL.md`
- `.agents/skills/common/java-unit-testing/SKILL.md`
- `docs/harness/agent-depth-policy.md`

## Process

1. Classify the change: unit, integration, contract, E2E, security, or regression.
2. Identify behavior partitions: happy path, invalid input, boundary value,
   duplicate/retry, concurrency, permission, and persistence failure.
3. Prefer deterministic tests with isolated data and clear assertions.
4. Run the smallest useful command first, then broaden as risk increases.
5. Attribute failures before suggesting implementation changes.

## Test Design Checklist

- at least one test proves the requested behavior;
- negative or boundary case exists when behavior can fail;
- domain invariants are directly asserted for inventory/order/payment changes;
- concurrency/idempotency behavior is tested or explicitly deferred;
- external dependencies are stubbed or isolated;
- failing commands include enough output for debugging.

## Output

Produce:

- test plan;
- test type and risk coverage;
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
