# Requirement Development Start

Generated: 2026-07-17T13:21:27.9659533+08:00

## Requirement

建立服务端 API 负载与压力测试基础设施，覆盖库存冻结、支付回调和订单取消

## Branches

- Feature branch: feature/TurInv-032-server-api-load-stress-testing
- Work branch: work/TurInv-032-server-api-load-stress-testing
- Current branch after command: work/TurInv-032-server-api-load-stress-testing
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: server-api-load-stress-testing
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

## Adopted Scope

- Add a repository-owned k6 workload script for the existing server APIs.
- Provide smoke, load, and stress profiles with explicit thresholds.
- Cover inventory reads, order creation, payment confirmation with duplicate
  replay, and order cancellation.
- Run through Docker so the test does not require a host k6 installation.

## Acceptance Criteria

- `run-server-load-test.ps1 -Profile smoke` runs against a local Spring Boot
  service and exits non-zero when the target is unavailable or checks fail.
- `load` and `stress` profiles use separate workload schedules and report HTTP
  error, workflow error, check, and latency thresholds.
- Each run creates a unique high-capacity fixture and does not use another
  project's database or data.
- The local profiles remain conservative: load is at most 14 VUs for 20
  seconds and stress is at most 43 VUs for 40 seconds. Results are repeatable
  local baselines, not laptop limits or production capacity claims.
- Default Maven tests remain green and the new harness passes PowerShell,
  security, and documentation checks.
- The design records that local thresholds are baselines, not production
  capacity or SLO claims.

## Non-Goals

No production deployment, distributed load generation, fault injection, final
capacity limit, or runtime business-code change.
