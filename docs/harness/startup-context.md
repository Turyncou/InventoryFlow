# Startup Context Process

InventoryFlow uses a startup context snapshot to reduce repeated repository
and environment scanning after Codex starts.

## Automatic Project Startup

When Codex starts or resumes in this trusted repository, the project-level
`SessionStart` hook in `.codex/hooks.json` automatically runs:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/codex-session-start-hook.ps1
```

The hook does not scan the project itself. It injects a first-turn instruction
that requires the model to actively refresh and read startup context with tool
calls before handling the user's first request. This is repository-scoped;
starting Codex outside InventoryFlow does not run this project hook.

If Codex says the project hook needs review, open the built-in `/hooks` UI from
this project and trust the InventoryFlow `SessionStart` hook.

## Manual Fallback

If hooks are disabled or untrusted, use the wrapper:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-codex-with-context.ps1
```

Pass Codex arguments after the script name when needed.

On the first user turn after startup or resume, the model must first run the
startup scan, then continue with the user's request. The scan is:

1. Run `harness/startup/collect-startup-context.ps1`.
2. Read `AGENTS.md`.
3. Read `docs/plans/development-progress.md`.
4. Read `docs/stable/project-capability-catalog.md`.
5. Read `docs/harness/context-map.md`.
6. Read `.codex/cache/startup-context.md`.
7. Check `git status --short --branch`.
8. Continue with the task-specific documents routed by the context map.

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
