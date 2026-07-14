# Verification

## Commands

- `Test-Path -LiteralPath .codex`
- `Get-Content -Raw -LiteralPath AGENTS.md`
- `Get-Content -Raw -LiteralPath docs/harness/overview.md`
- `Get-Content -Raw -LiteralPath docs/harness/context-map.md`
- `Get-Content -Raw -LiteralPath docs/harness/episode-format.md`
- `Get-Content -Raw -LiteralPath docs/harness/rag-mcp-usage.md`
- `codex --help`
- `codex exec --help`
- `codex debug prompt-input "配置加载检查"`
- `git status --short`

## Result

The project files were written successfully. `codex debug prompt-input` completed with exit code 0, but that debug path renders a read-only prompt context, so it is not proof that runtime sandbox settings are active in an interactive session.

No Java build or test command was run because this change only affects Codex project configuration and harness documentation.

