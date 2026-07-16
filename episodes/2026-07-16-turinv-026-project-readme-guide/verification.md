# Verification

- `git diff --check`: passed.
- Required file and HTML sanity checks: passed.
- `rg` check for external URLs in README and guide: no matches.
- Work commit hook: passed branch, policy, security, commit-message checks; Java and CI checks skipped because no matching files changed.
- Work and feature push hooks: passed.
- Release push hook: passed.
- Java tests were not rerun because this change only adds documentation and a static guide.
- Browser screenshot verification was not available in this shell session; the guide includes responsive CSS and a progressive clipboard enhancement.
