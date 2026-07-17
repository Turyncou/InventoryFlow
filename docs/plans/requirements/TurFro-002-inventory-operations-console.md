# Requirement Development Start

Generated: 2026-07-16T17:11:26.4502325+08:00

## Requirement

设计并实现前端界面

## Initial Scope

- Establish a maintainable React + TypeScript + Vite frontend foundation rather
  than a disposable static page.
- Define application entry, feature components, API client, shared types,
  testing, build, and environment configuration boundaries.
- Deliver the first browser-facing inventory operations console on that
  foundation, with inventory, order, payment, cancellation, and ledger states.
- Include loading, empty, success, error, and recovery states in the UI model.
- Apply the local frontend development standard and visible frontend checks.

## Branches

- Feature branch: feature/TurFro-002-inventory-operations-console
- Work branch: work/TurFro-002-inventory-operations-console
- Current branch after command: bugfix/TurInv-028-requirement-command-unicode
- Initial branch: bugfix/TurInv-028-requirement-command-unicode

## Resolution

- Resolution reason: new feature branch
- Feature hint: inventory-operations-console
- Supplied feature branch: (none)
- Reused feature branch: (none)
- Release branch: (none)
- Extra work branch: False
- Task prefix: TurFro

## Startup Context

- Local snapshot: .codex/cache/startup-context.md
- Stable tool inventory: docs/standards/project-tool-inventory.md

## Required Reading

- AGENTS.md
- docs/harness/context-map.md
- docs/domain/domain-rules.md
- docs/domain/invariants.md
- docs/domain/state-machine.md
- docs/engineering/technical-guidelines.md
- docs/engineering/verification.md
- .agents/agents/frontend-development-agent.md
- .agents/agents/ui-acceptance-agent.md

## Next Steps

- Clarify acceptance criteria and non-goals.
- Choose the responsible role agent.
- Write or update feature design under docs/design/.
- Implement on the work branch only.
- Run verification before MR.
- Run self-learning review after feature completion.
