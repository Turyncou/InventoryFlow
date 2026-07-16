# Task

Fix the self-learning mechanism so user corrections become durable framework
capabilities.

## User Request

The user clarified that self-learning should not merely record mistakes. When
the user points out an error, the framework should learn from it and improve the
harness.

## Acceptance Criteria

- User corrections trigger failure attribution.
- A reusable capability must be extracted from the correction.
- The capability must be persisted to the owning agent, skill, doc, hook, rule,
  or memory when reusable.
- A replay check must explain how the next similar task changes.

## Non-Goals

- No Java business code changes.
- No new runtime orchestrator.
