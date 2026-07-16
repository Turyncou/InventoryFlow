# Verification

Command:

```powershell
codex debug prompt-input "verify InventoryFlow rules parser"
```

Result:

- Exit code: 0.
- No `Error parsing rules` warning was emitted.
- Prompt input JSON rendered successfully.

Readback:

- `.codex/rules/default.rules` contains `pattern = ["git", "push", "origin"]` with work, feature, and release push examples.
