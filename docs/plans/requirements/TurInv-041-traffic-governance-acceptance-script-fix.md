# Requirement Development Start

Generated: 2026-08-03T02:21:09.5293175+08:00

## Requirement

修复多实例流量治理正式验收脚本：在 Windows PowerShell 5 下使用 k6 分阶段验证健康流量和并发过载，避免误报并保留受控拒绝断言

## Branches

- Feature branch: feature/TurInv-041-traffic-governance-acceptance-script-fix
- Work branch: work/TurInv-041-traffic-governance-acceptance-script-fix
- Current branch after command: work/TurInv-041-traffic-governance-acceptance-script-fix
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: traffic-governance-acceptance-script-fix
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

## Acceptance Criteria

1. The verification entry point runs on Windows PowerShell 5 and PowerShell 7.
2. The k6 profile completes the healthy routing phase before starting the
   overload phase, so rate limiting cannot create false health failures.
3. The profile fails on unexpected statuses, requires zero health failures,
   and requires at least one bounded admission rejection.
4. The default production stack and existing business tests remain unchanged.

## Verification Evidence

- k6 healthy phase: 49 successful health responses and zero health failures.
- k6 overload phase: 71 bounded admission rejections and zero unexpected
  responses.
- Default production smoke remains separately verified on port `8080`.
