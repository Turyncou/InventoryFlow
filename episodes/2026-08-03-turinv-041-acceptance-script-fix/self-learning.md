# Self-Learning

- Do not use PowerShell 7-only `ForEach-Object -Parallel` in repository gates
  unless the required shell is explicitly enforced.
- Separate healthy traffic and overload traffic into sequential test phases;
  a shared global check threshold creates false failures.
- Keep admission rejection metrics explicit so a bounded `503` is evidence of
  protection, not an undiagnosed test failure.
