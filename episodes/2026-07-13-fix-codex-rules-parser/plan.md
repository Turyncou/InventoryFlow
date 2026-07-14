# Plan

- Reproduce or verify the reported parser failure path with Codex debug tooling.
- Identify why the example did not match the prefix rule.
- Update `.codex/rules/default.rules` with the smallest parser-compatible policy surface.
- Verify with `codex debug prompt-input "verify InventoryFlow rules parser"`.
- Record concise episode evidence.
