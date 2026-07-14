# Failure Attribution

Use this guide when tests fail or behavior is wrong.

## Process

1. Reproduce the failure.
2. Identify the violated invariant or rule.
3. Trace the failure to the responsible layer.
4. Add or preserve a regression test.
5. Fix the root cause.
6. Re-run verification.
7. Record attribution in the episode final report.

## Attribution Categories

- Requirement ambiguity
- Missing context
- Incorrect domain model
- Transaction boundary error
- Concurrency control error
- Idempotency error
- State machine error
- Ledger consistency error
- Test setup error
- Environment/dependency error

## Examples

If concurrent order creation produces more paid quantity than initialized inventory, use:

```text
Concurrency control error
```

If repeated payment callbacks deduct frozen inventory twice, use:

```text
Idempotency error
```

If `CANCELLED -> PAID` is allowed, use:

```text
State machine error
```

