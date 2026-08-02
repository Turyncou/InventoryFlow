# Requirement Development Start

Generated: 2026-08-03T03:44:50.7092877+08:00

## Requirement

修复生产风险：锁定前端直接依赖、让生产 smoke 写入必须显式授权、清理过期分支状态文档，并补充正式部署前置检查

## Branches

- Feature branch: feature/TurInv-043-production-risk-hardening
- Work branch: work/TurInv-043-production-risk-hardening
- Current branch after command: work/TurInv-043-production-risk-hardening
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: production-risk-hardening
- Supplied feature branch: (none)
- Reused feature branch: (none)
- Release branch: release/0.1.0
- Extra work branch: False
- Task prefix: TurInv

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


## Next Steps

- Clarify acceptance criteria and non-goals.
- Choose the responsible role agent.
- Write or update feature design under docs/design/.
- Implement on the work branch only.
- Run verification before MR.
- Run self-learning review after feature completion.
