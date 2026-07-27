---
name: using-powershell-safely
description: Use before running PowerShell commands in InventoryFlow, especially commands containing Git commit messages, JSON, paths, or nested quoting.
---

# Using PowerShell Safely

PowerShell is the project shell. Treat argument boundaries as part of the
implementation, not as presentation details.

## Required Practice

1. Prefer one purpose per command. Run inspection, mutation, and verification
   as separate tool calls when practical.
2. Prefer `-LiteralPath` for paths and `-File` with named parameters for
   scripts. Avoid building a command string that contains another shell.
3. For Git commit messages containing required double quotes, use PowerShell
   single-quoted arguments:

   ```powershell
   git commit -m 'TurFro-002 feat "summary"' `
     -m '原因: reason' `
     -m '改动: change' `
     -m '影响: impact'
   ```

4. Do not mix JSON escaping, PowerShell escaping, and Git quoting in one
   interpolated string. If a command becomes hard to read, use a temporary
   argument array or a commit message file created with `apply_patch`.
5. After any command with nested quoting, inspect its exit code and verify the
   resulting state with `git status`, a file readback, or a focused test.

6. Maven test selectors containing commas are unsafe through this repository's
   PowerShell wrapper because the wrapper reparses `@args`. Prefer one
   `-Dtest=ClassName` invocation per command, or invoke cached Maven directly
   with Java 17+ when a combined selector is required.

## Git Message Preflight

Before committing, verify the intended subject literally matches:

```text
TurInv-###|TurFro-### type "说明"
原因:
改动:
影响:
```

The repository commit hook remains authoritative. This skill reduces malformed
invocations before the hook runs; it does not bypass the hook.

## Safety Boundaries

Never use this skill to weaken approval, sandbox, branch, or system-file
protection. Do not pass untrusted text into `Invoke-Expression`. Prefer
argument arrays and literal paths for commands that modify Git or files.
