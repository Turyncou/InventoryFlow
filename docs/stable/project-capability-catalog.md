# InventoryFlow Project Capability Catalog

## Purpose

This is the global function and requirement navigation for InventoryFlow. It
records shipped capabilities together with unfinished, deferred, researched,
and rejected candidates. It is a navigation index, not a replacement for
feature designs, test reports, or episodes.

At startup, read this catalog after `docs/plans/development-progress.md` to
understand the project's current capability shape before choosing work.

## Statuses

- `implemented`: released and verified on the listed release branch.
- `in-progress`: an active feature/work flow exists.
- `candidate`: accepted for discovery but not implementation-ready.
- `needs-research`: value, market evidence, or feasibility is incomplete.
- `deferred`: valuable but intentionally postponed.
- `rejected`: out of scope or not worth the current investment.

## Capability Map

| Area | Capability | Status | Requirement / evidence |
| --- | --- | --- | --- |
| Business | Product and inventory foundation | implemented | `docs/plans/requirements/TurInv-015-product-inventory-foundation.md`; release `0.1.0` |
| Business | Order creation and atomic stock freeze | implemented | `docs/plans/requirements/TurInv-016-order-stock-reservation.md`; release `0.1.0` |
| Business | Payment confirmation, idempotent deduction | implemented | `docs/plans/requirements/TurInv-017-payment-idempotent-deduction.md`; release `0.1.0` |
| Business | Order cancellation and inventory release | implemented | `docs/plans/requirements/TurInv-018-order-cancellation-ledger.md`; release `0.1.0` |
| Business | Inventory ledger traceability | implemented | `docs/domain/invariants.md`; covered by TurInv-015..018 tests |
| Reliability | High-concurrency and availability test standard | implemented | `docs/standards/high-concurrency-testing.md`; TurInv-019 |
| Reliability | Production-equivalent database lock/isolation verification | implemented | `docs/plans/requirements/TurInv-031-production-db-lock-isolation-verification.md`; release `0.1.0` |
| Reliability | Load, stress, soak, spike, and fault testing tooling | implemented | `docs/design/TurInv-032-server-api-load-stress-testing.md`; R-021-02; release/0.1.0 |
| Reliability | Timeout, retry, degradation, health, and recovery contracts | implemented | `docs/plans/requirements/TurInv-036-inventoryflow.md`; `docs/design/TurInv-036-timeout-retry-recovery-contracts.md`; release `0.1.0` |
| Reliability | Million-scale traffic governance and capacity planning | implemented | `docs/plans/requirements/TurInv-039-million-scale-traffic-governance-goal.md`; release `0.1.0` |
| Reliability | Portable multi-instance traffic governance baseline | implemented | `docs/plans/requirements/TurInv-040-multi-instance-traffic-governance-baseline.md`; `deploy/compose.traffic-governance.yml`; release `0.1.0` |
| Operations | Portable PostgreSQL production runtime baseline | implemented | `docs/plans/requirements/TurInv-037-production-portable-runtime.md`; `deploy/compose.production.yml`; release `0.1.0` |
| Operations | Inventory and ledger reconciliation/repair | needs-research | `docs/plans/requirements/TurInv-021-goal-oriented-discovery.md` (R-021-03) |
| Security | Authorization, sensitive-data, and audit verification | implemented | `docs/design/TurInv-045-api-authentication-authorization.md`; bounded API authentication and role authorization baseline |
| Frontend | Frontend role and UI acceptance workflow | implemented | `.agents/agents/frontend-development-agent.md`; TurFro-001 |
| Frontend | React/Vite operator inventory console foundation | implemented | `docs/design/TurFro-002-inventory-operations-console.md`; `frontend/`; release `0.1.0` |
| Frontend | Commercial-grade dynamic operator console | implemented | `docs/plans/requirements/TurFro-004-commercial-grade-operations-console.md`; release `0.1.0` |
| Frontend | Browser acceptance automation with Playwright and axe | implemented | `frontend/playwright.config.ts`, `frontend/e2e/`; 6 desktop/mobile tests pass; release `0.1.0` |
| Harness | Startup context and project tool inventory | implemented | `docs/harness/startup-context.md`; release `0.1.0` |
| Harness | Requirement-start skill and branch automation | implemented | `docs/harness/requirement-development-command.md`; release `0.1.0` |
| Harness | Hooks, branch/MR gates, and visible verification summaries | implemented | `docs/harness/hooks.md`; TurInv-020 |
| Harness | Goal-oriented requirements exploration | implemented | `.agents/agents/goal-oriented-requirements-exploration-agent.md`; TurInv-021 |
| Harness | Goal-driven research and automatic development entry | implemented | `.agents/skills/common/explore-and-start-development/SKILL.md`; TurInv-025 |
| Harness | Persisted project goal for parameterless exploration | implemented | `docs/stable/project-direction.md`; `.agents/skills/common/explore-and-start-development/SKILL.md`; TurInv-027 |
| Harness | Resume unfinished project work entry | implemented | `.agents/skills/common/continue-project-work/SKILL.md`; TurInv-025 |
| Harness | InventoryFlow self-learning workflow | implemented | `docs/harness/self-learning.md`; `.agents/agents/harness-learning-agent.md` |
| Harness | Opt-in Codex project memory | implemented | [TurInv-047](../design/codex-project-memory.md) · `release/0.1.0`; automatic capture and candidate dispatch verified, official hidden evaluation pending |
| Scope | Current project commercial revenue and ROI analysis | rejected | Experimental project boundary; not a product requirement |
| Documentation | Project README and visual guide | implemented | `README.md`; `docs/guide/index.html`; TurInv-026; release synchronization contract TurInv-044 |

## Maintenance Contract

The owning agent updates this catalog when a requirement changes status, not
only when a new requirement is created:

1. Exploration adds or updates a candidate with value evidence and a detailed
   requirement link.
2. Requirement analysis changes it to `in-progress` only after acceptance
   criteria and a feature/work branch exist.
3. Testing and acceptance attach verification links before the MR.
4. A feature MR changes it to `implemented` only after it reaches `release/*`.
5. Deferred, rejected, and superseded entries remain visible with a reason.

Every entry should eventually link goal -> requirement -> design -> code ->
test -> functional/UI acceptance -> release evidence. Do not delete an
implemented entry because it is complete; its historical presence is part of
the project's function map.
