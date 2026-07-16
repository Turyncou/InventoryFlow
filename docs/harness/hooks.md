# Harness Hooks

InventoryFlow uses hooks to connect autonomous Git work with verification and safety checks.

## Layers

- `.codex/hooks.json` defines Codex lifecycle hooks for this project. The
  project-level `SessionStart` hook runs
  `harness/hooks/codex-session-start-hook.ps1` on startup and resume to install
  a first-turn model scanning instruction. The hook does not scan the project
  itself. The `Stop` hook runs
  `harness/hooks/codex-stop-hook.ps1`, which preserves stdout for Codex's
  optional Stop hook JSON response and sends check logs to stderr.
- `.githooks/` contains Git hooks that enforce branch, commit-message, and pre-push policy.
- `harness/hooks/inventoryflow-checks.ps1` is the shared implementation used by both layers.
- `harness/startup/start-codex-with-context.ps1` is the manual fallback startup
  wrapper when Codex hooks are disabled or untrusted.

Run this once after cloning or after hooks are added:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/install-git-hooks.ps1
```

This sets `core.hooksPath` to `.githooks` for the local repository.

For normal Codex startup in this trusted repository, start Codex from the
project folder with the usual `codex` command. The project-level
`SessionStart` hook tells the model to run the startup scan on the first user
turn before answering or editing. The scan refreshes
`.codex/cache/startup-context.md`, which is local and ignored by Git; durable
project tool knowledge belongs in `docs/standards/project-tool-inventory.md`.

If Codex reports that the project hook needs review, use the built-in `/hooks`
UI in this repository to trust it. This project hook is not installed globally
and does not affect Codex sessions started outside InventoryFlow.

## Codex Permission Policy

Codex's Windows `workspace-write` sandbox treats `.git` and `.codex` as
managed read-only paths in this repository. InventoryFlow therefore permits
project-level `danger-full-access` only when approval prompts remain enabled:

```toml
approval_policy = "on-request"
sandbox_mode = "danger-full-access"
```

Do not use `approval_policy = "never"` with `danger-full-access`, and do not use
`--dangerously-bypass-approvals-and-sandbox`. Dangerous actions must remain
visible to the user for approval.

## Codex Stop Hook Output Contract

Codex treats non-empty Stop hook stdout as structured hook JSON. Normal logs on stdout can produce `hook returned invalid stop hook JSON output`. For that reason, project Stop hooks must either emit no stdout or emit a deliberately validated Stop hook JSON response. Human-readable diagnostics, command output, and test logs must go to stderr.

All InventoryFlow hooks should produce visible status output. Git hooks write
normal progress to stdout. Codex hooks must keep stdout reserved for hook
protocol JSON when the event expects JSON, so their raw progress and diagnostics
go to stderr. The SessionStart hook returns valid JSON with the first-turn scan
instruction on stdout; it does not run collector commands itself.

The Stop hook must not turn successful checks into a non-zero continuation cycle. When Stop checks pass, `harness/hooks/codex-stop-hook.ps1` exits `0` and emits valid Codex hook JSON on stdout with a `systemMessage` that tells the agent to report a Hook Summary in the final response. Ordinary stdout/stderr from successful hooks is not guaranteed to be shown directly in the Codex CLI transcript. When Stop checks fail, the hook blocks completion so the failed check can be reported and fixed.

The Stop hook summary must be derived from the shared check output. Do not
hard-code pass, skip, or failure text in `codex-stop-hook.ps1`; otherwise the
conversation can report stale information, such as saying the functional check
was skipped after `app/mvnw.cmd` exists and Maven tests actually ran.

Stop hooks are also responsible for blocking an agent from finishing when required checks fail. For Codex, the failure path is:

- write an actionable continuation prompt to stderr;
- exit with code `2`;
- keep stdout empty unless returning validated Stop hook JSON.

The shared check script logs start, per-check status, failures, and success. `harness/hooks/codex-stop-hook.ps1` is the Codex adapter that captures shared check output, writes human-readable hook text to a temp log, replays that log through `cmd.exe` to stderr, and keeps stdout reserved for Codex hook JSON. Do not use PowerShell `Write-Host`, `Write-Warning`, or `Write-Error` in the Codex Stop adapter; in this environment they can either pollute stdout or turn diagnostics into hook failures.

## Multi-Agent Completion Visibility

InventoryFlow may use official Codex multi-agent tools for parallel review or
implementation. Project hooks can add visible lifecycle output, including
`SubagentStop` hook output when supported by the active Codex runtime, but the
repository should not assume a project-level config can automatically wake the
main agent when a child agent finishes.

For now, use one of these patterns:

- Prefer bounded `wait_agent` calls with a long enough timeout when the main
  thread is blocked on the child result.
- If the work is not blocking, continue useful local work and consume the
  official subagent completion notification when it arrives in the conversation.
- Do not close a still-running subagent only because a short wait timed out;
  close it only when the result is no longer useful or the task is being
  cancelled.

## Checks

- Syntax: validates changed JSON files and checks `.codex/config.toml` for unsafe sandbox settings.
- Java syntax/style: runs `harness/hooks/java-syntax-style-agent.ps1` for changed Java files. The authoritative standard is the vendored Alibaba Java Development Manual skill set under `.agents/skills/common/java-*`; the script automates the subset that can be checked deterministically.
- CI constraints: runs `harness/hooks/ci-constraints-agent.ps1` for changed GitHub Actions workflow files. It checks workflow name/trigger/permissions declarations, blocks `permissions: write-all`, `pull_request_target`, direct pushes to `main`/`master`, Codex approval bypass flags, and obvious inline secrets.
- Security: allows `sandbox_mode = "danger-full-access"` only with `approval_policy = "on-request"`, blocks dangerous sandbox bypass flags, and scans changed files for common secret patterns.
- Branch policy: blocks commits on `master` or `main`; repository changes must
  be committed from `work/*` or `bugfix/*`; feature, work, and bugfix branch
  names must carry the owning `TurInv-###` or `TurFro-###` task number.
- Push policy: allows agent pushes only from `work/*`, `bugfix/*`, `feature/*`, or `release/*`; direct pushes to `master` or `main` remain forbidden.
- Commit message: requires `<TurInv|TurFro>-[任务号] <type> "本次改动说明"` plus `原因:`, `改动:`, and `影响:` lines. Use `TurFro` for frontend features. Allowed types are `feat`, `fix`, `test`, `docs`, `ci`, `build`, `refactor`, `style`, `perf`, and `chore`.
- Functional: runs the Java syntax/style compile check, then `app\mvnw.cmd test` when `app/` exists; skips with a clear message while the Java app is absent.

## Workflow Placement

1. Create or switch to a `work/*` branch for feature implementation, or a `bugfix/*` branch for feature bug fixes.
2. Make changes and run targeted checks locally.
3. Commit with the required `<TurInv|TurFro>-*` message format.
4. Push the `work/*` or `bugfix/*` branch and open an MR into the matching `feature/*` branch.
5. Use review skills or a review agent before promotion to `feature/*` and then `release/*`.

Only the user may approve release-to-`master`.
