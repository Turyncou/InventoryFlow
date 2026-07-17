# Project Tool Inventory

This file is the stable inventory of tools and automation that agents should
know before starting InventoryFlow work.

Runtime machine details are not stored here. Run
`harness/startup/collect-startup-context.ps1` to refresh the local startup
snapshot under `.codex/cache/startup-context.md`.

## Codex And Harness Tools

- `.codex/config.toml`: project Codex runtime policy.
- `.codex/hooks.json`: repository-scoped Codex lifecycle hooks. Current project
  hooks install a first-turn startup scan instruction on `SessionStart`, run
  Stop checks, and use PreToolUse protection for direct pushes to `main` or
  `master`.
- `harness/hooks/inventoryflow-checks.ps1`: shared syntax, security,
  functional, branch, and commit-message checks.
- `harness/hooks/codex-session-start-hook.ps1`: project-level Codex
  `SessionStart` adapter that returns valid hook JSON instructing the model to
  perform the startup scan on the first user turn.
- `.githooks/pre-commit`: blocks unsafe branch commits and runs local checks.
- `.githooks/commit-msg`: enforces the `TurInv-###` and `TurFro-###` commit
  message format.
- `.githooks/pre-push`: blocks forbidden pushes and runs push checks.

## Startup Context Tools

- `harness/startup/collect-startup-context.ps1`: collects system information,
  installed tool versions, project signals, and a shallow directory overview.
- `harness/startup/start-codex-with-context.ps1`: manual fallback wrapper that
  refreshes the startup context snapshot, then starts `codex` with any supplied
  arguments.
- `docs/plans/development-progress.md`: cross-session progress handoff document
  that every new session must read after `AGENTS.md`.
- `.agents/skills/common/start-requirement-development/`: preferred Codex skill
  for starting requirement development from a natural-language requirement.
- `docs/harness/user-commands.md`: project-level conversation shortcuts such as
  `@start-requirement`. Official Codex slash commands are not project tools.
- `harness/startup/start-requirement-development.ps1`: starts a requirement
  development flow by refreshing startup context, preparing feature/work
  branches, and writing a planning artifact.
- `.codex/cache/startup-context.md`: local generated startup snapshot. This path
  is ignored by Git and may differ by machine.

## Agent And Skill Tools

- `.agents/agents/`: role agents for requirements, implementation, testing,
  acceptance, frontend development, UI acceptance, bugfix, MR review, and
  harness learning.
- `.agents/skills/common/`: shared project skills, including Java standards,
  verification, self-learning, RAG context, and debugging.
- `.agents/skills/inventoryflow/`: domain-specific inventory, payment, ledger,
  concurrency, and state-machine skills.

## Java And Frontend Project Tools

The Java application exists under `app/`. A frontend package is not present
yet. When a frontend package is added, update this inventory with:

- build command;
- test command;
- lint or formatting command;
- CI entry point;
- required local services.

## Maintenance Rule

The `grafana/k6` Docker image provides the repository-owned smoke, load, and
stress API workload runner under `harness/testing/`; no host k6 installation is
required.

Update this file when a durable project tool, script, agent, skill, or command
changes. Do not record per-machine paths, timestamps, temporary logs, or
one-off command output here.
