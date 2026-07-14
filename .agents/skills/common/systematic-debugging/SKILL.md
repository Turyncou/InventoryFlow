---
name: systematic-debugging
description: Use when tests fail, runtime behavior is wrong, errors appear, or an attempted fix did not solve the problem.
---

# Systematic Debugging

Find root cause before fixing.

## Process

1. Read the full error output.
2. Reproduce consistently.
3. Identify what changed or which invariant is violated.
4. Trace data flow to the source of the bad state.
5. Form one hypothesis.
6. Test the hypothesis with the smallest check.
7. Fix the root cause.
8. Verify and record failure attribution.

## Avoid

- Guessing fixes.
- Changing multiple variables at once.
- Treating symptoms as root cause.
- Claiming an environment issue without evidence.

