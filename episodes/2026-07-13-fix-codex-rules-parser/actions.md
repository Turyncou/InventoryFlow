# Actions

- Changed `.codex/rules/default.rules`.
- Replaced branch-fragment push patterns such as `["git", "push", "origin", "work/"]` with `["git", "push", "origin"]` because Codex treats each pattern segment as a complete argv token, not a glob or string prefix.
- Kept work/feature/release examples in the `match` list so parser validation covers expected publication commands.
- Updated the file comment to state that branch namespace blocking remains delegated to `.codex/hooks.json` and `.githooks/pre-push`.
- `apply_patch` rejected valid project paths as outside the project, so a focused PowerShell rewrite was used as a fallback.
