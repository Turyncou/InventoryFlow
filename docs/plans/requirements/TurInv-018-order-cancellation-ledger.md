# Requirement Development Start

Generated: 2026-07-16T13:29:58.3535891+08:00

## Requirement

实现订单取消与库存释放能力：CREATED订单可以取消并置为CANCELLED，冻结库存必须释放回可用库存且只释放一次，PAID订单不能取消，所有释放必须写入库存流水。

## Branches

- Feature branch: feature/TurInv-018-order-cancellation-ledger
- Work branch: work/TurInv-018-order-cancellation-ledger
- Current branch after command: work/TurInv-018-order-cancellation-ledger
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: order-cancellation-ledger
- Supplied feature branch: 
- Reused feature branch: 
- Release branch: release/0.1.0
- Extra work branch: False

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
