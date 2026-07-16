# Verification

## Commands

- `Get-Content -Raw -LiteralPath .codex/rules/default.rules`
- `Get-Content -Raw -LiteralPath docs/harness/git-branching-policy.md`
- `Select-String -Path AGENTS.md -Pattern "git-branching-policy|branch and MR"`
- `codex debug prompt-input "分支MR策略配置检查"`
- `git status --short`

## Result

All file inspections completed successfully.

`codex debug prompt-input "分支MR策略配置检查"` exited with code 0.

`git status --short` showed the policy files as uncommitted local changes. No Java tests were run because this change only updates harness and Git workflow policy.
