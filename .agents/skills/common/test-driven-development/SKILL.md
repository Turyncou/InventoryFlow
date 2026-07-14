---
name: test-driven-development
description: Use when adding behavior, fixing a bug, changing business logic, or implementing project code that should be verified by tests.
---

# Test-Driven Development

Write the failing test before production code.

## Cycle

1. Write a minimal test for the desired behavior or bug.
2. Run it and confirm it fails for the expected reason.
3. Implement the smallest change that passes.
4. Run the targeted test.
5. Run broader verification when the change can affect other behavior.

## Red Flags

- Code before test.
- Test passes immediately without proving anything new.
- Manual testing replaces automated tests for business logic.
- Fixing a bug without preserving a regression test.

