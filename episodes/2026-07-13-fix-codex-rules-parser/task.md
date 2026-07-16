# Task

User reported Codex rules parsing failure for `.codex/rules/default.rules`:

- Parser expected every example to match a rule.
- `pattern = ["git", "push", "origin", "work/"]` did not match `git push origin work/TurInv-001-codex-policy`.

Acceptance criteria:

- Rules file parses without the reported warning.
- Git push publication policy remains documented and protected by hooks.

Non-goals:

- Do not change Java application behavior.
- Do not weaken sandbox mode or master/main push protection.
