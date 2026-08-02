# Requirement Development Start

Generated: 2026-08-02T22:41:33.6725039+08:00

## Requirement

建立可移植的多实例流量治理与容量验证基线：支持健康实例摘除、可配置权重分配、限流与过载保护，并用本地可重复压测验证流量分配和容量指标

## Branches

- Feature branch: feature/TurInv-040-multi-instance-traffic-governance-baseline
- Work branch: work/TurInv-040-multi-instance-traffic-governance-baseline
- Current branch after command: work/TurInv-040-multi-instance-traffic-governance-baseline
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: multi-instance-traffic-governance-baseline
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

## Implementation Evidence

- Added `deploy/compose.traffic-governance.yml` with two backend instances and
  an isolated PostgreSQL volume.
- Added `deploy/nginx.traffic-governance.conf` with least-connection routing,
  3:1 weights, passive failure exclusion, and bounded admission limiting.
- Added instance identity to `/api/health` for distribution evidence.
- Added `harness/testing/run-traffic-governance-test.ps1` and its k6 profile.

## Verification Evidence

- `app\mvnw.cmd test`: 35 tests passed.
- `powershell -File harness/hooks/java-syntax-style-agent.ps1 -Compile`:
  passed.
- `docker compose config`: passed for the traffic governance stack.
- k6 healthy routing profile: 49/49 checks passed, 0% HTTP failures.
- Weighted sample: `backend-a=31`, `backend-b=9` from 40 requests.
- Failure exclusion: after stopping `backend-b`, 12/12 requests reached
  `backend-a`.
- Recovery sample after restarting `backend-b`: `backend-a=31`, `backend-b=9`.
- Admission sample: `200=43`, `503=17` under intentionally excessive traffic.
