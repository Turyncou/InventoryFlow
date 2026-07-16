# Verification

- `git diff --check`: passed.
- Repository search confirmed the exploration command is documented without a parameter.
- Repository search confirmed the skill and command docs reference `docs/stable/project-direction.md`.
- `codex debug prompt-input "InventoryFlow project exploration command reads docs/stable/project-direction.md without arguments"`: passed with exit code 0.
- No Java tests were run because this is a harness and documentation change.
