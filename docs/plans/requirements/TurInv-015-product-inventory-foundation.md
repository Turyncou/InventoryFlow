# Requirement Development Start

Generated: 2026-07-16T13:28:01.4919965+08:00

## Requirement

根据项目背景完成商品与库存基础能力：支持商品定义、库存初始化、库存可用量与冻结量持久化，为后续下单冻结、支付扣减、取消释放提供一致的数据基础。

## Branches

- Feature branch: feature/TurInv-015-product-inventory-foundation
- Work branch: work/TurInv-015-product-inventory-foundation
- Current branch after command: work/TurInv-015-product-inventory-foundation
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: product-inventory-foundation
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
