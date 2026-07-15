# Startup Context Process

InventoryFlow uses a startup context snapshot to reduce repeated repository
and environment scanning after Codex starts.

## Standard Startup

Start Codex from this repository with:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-codex-with-context.ps1
```

Pass Codex arguments after the script name when needed:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-codex-with-context.ps1 --help
```

The wrapper runs `harness/startup/collect-startup-context.ps1` first, then
starts `codex`.

After Codex starts, read:

1. `AGENTS.md`
2. `docs/plans/development-progress.md`
3. `docs/harness/context-map.md`
4. `docs/harness/user-commands.md`
5. The task-specific documents routed by the context map

## Start Requirement Development

Use `harness/startup/start-requirement-development.ps1` when beginning work on a
specific requirement. It refreshes startup context, prepares the feature/work
branch pair, and writes a requirement start file under `docs/plans/requirements/`.

See `docs/harness/requirement-development-command.md` for parameters and branch
rules.

## Snapshot Contents

The generated local snapshot is written to:

```text
.codex/cache/startup-context.md
```

It contains:

- system and PowerShell information;
- installed tool paths and versions for Git, Codex, Java, Maven, Gradle, Node,
  Docker, Python, and related tools;
- project signals such as `.codex`, `.githooks`, `.agents`, and Java build
  files;
- a shallow directory overview excluding heavy generated folders.
- recommended startup reads, including the development progress document.

## Stable Tool Inventory

Use `docs/standards/project-tool-inventory.md` for durable project tool
knowledge. Agents may update that file when a project tool, command, script,
agent, or skill becomes part of the normal workflow.

Do not commit `.codex/cache/startup-context.md`; it is machine-local runtime
context.

## Optimization Rule

When repeated work shows that startup scanning still misses useful context,
improve the collector script and update the stable tool inventory in the same
task. Record the change in an episode when it affects harness behavior.
