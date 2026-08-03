# Verification

- `release-documentation-check.ps1 -Branch release/0.1.0`: passed for README and
  `docs/guide/index.html`.
- `inventoryflow-checks.ps1 -Mode pre-commit`: passed.
- `git diff --check`: passed.
- README and visual guide both contain the current release baseline.
