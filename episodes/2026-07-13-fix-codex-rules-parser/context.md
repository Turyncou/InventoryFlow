# Context

- `AGENTS.md`: routed the task through harness workflow and policy context.
- `docs/harness/context-map.md`: identified required harness context for Codex rules changes.
- `docs/harness/harness-evolution.md`: required smallest durable harness surface and Codex prompt-input verification.
- `docs/harness/episode-format.md`: established that harness workflow changes require an episode.
- `docs/harness/overview.md`: confirmed harness role around agent workflow and verification.
- `docs/harness/rag-mcp-usage.md`: confirmed no external retrieval was needed because local context was sufficient.
- `docs/harness/hooks.md`, `.codex/hooks.json`: confirmed branch namespace and main/master protections are enforced by hooks.
- `.codex/config.toml`, `.codex/rules/default.rules`: specific Codex policy files under change.
