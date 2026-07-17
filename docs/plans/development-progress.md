# Development Progress

This file is the first progress document to read when starting or resuming a
Codex session for InventoryFlow.

Keep it concise and current. It should summarize the latest development state,
not replace episodes, design documents, or Git history.

## Startup Rule

Every new session must read this file after `AGENTS.md` and before planning or
editing.

## Release Baseline

- Current release branch: `release/0.1.0`
- Release includes the minimum runnable Spring Boot framework, startup context
  workflow, requirement-start skill, MR/branch gates, requirement-start script
  fixes through `TurInv-012`, product/inventory foundation through
  `TurInv-015`, order stock reservation through `TurInv-016`, and payment
  idempotent deduction through `TurInv-017`, and order cancellation ledger
  through `TurInv-018`, high-concurrency testing standards through
  `TurInv-019`, Stop Hook summary repair through `TurInv-020`, and the
  React/Vite frontend foundation through `TurFro-002`, and PowerShell argument
  safety capability through `TurInv-029`, capability-pool review through
  `TurInv-030`, and production database verification through `TurInv-031`.

## Active Feature Set

The user confirmed splitting the project foundation into separate feature
branches:

| Task | Feature | Status |
| --- | --- | --- |
| `TurInv-015` | `product-inventory-foundation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-016` | `order-stock-reservation` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-017` | `payment-idempotent-deduction` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-018` | `order-cancellation-ledger` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-019` | `high-concurrency-testing-standards` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-020` | `stop-hook-summary` | merged into `release/0.1.0`; merged branches deleted |
| `TurFro-001` | `frontend-agent` | documentation/workflow update in progress |
| `TurInv-021` | `goal-oriented-requirements-exploration` | agent and initial discovery list in progress |
| `TurInv-022` | `project-capability-catalog` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-023` | `local-reference-materials` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-024` | `rag-mcp-runtime-source` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-025` | `development-control-skills` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-026` | `project-readme-guide` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-027` | `project-goal-explore-command` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-028` | `requirement-command-unicode` | merged into `release/0.1.0`; merged branches deleted |
| `TurFro-002` | `inventory-operations-console` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-029` | `powershell-command-safety` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-030` | `capability-pool-review` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-031` | `production-db-lock-isolation-verification` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-032` | `server-api-load-stress-testing` | in progress |

## Current Active Feature

- Task number: `TurInv-032`
- Feature branch: `feature/TurInv-032-server-api-load-stress-testing`
- Active work branch: `work/TurInv-032-server-api-load-stress-testing`
- Scope: k6 smoke, load, and stress workloads for existing server APIs.
- Status: requirement analysis and implementation in progress.

## Current Work Summary

- The product foundation is complete on `release/0.1.0`: product inventory,
  order creation/freeze, payment confirmation/deduction, cancellation/release,
  and ledger tracking.
- Current workflow update makes high-concurrency/high-availability testing
  explicit: deterministic concurrency tests, load/stress/soak/spike/fault
  testing, and production-equivalent database verification when required.
- Frontend work now has a dedicated `TurFro-###` task prefix and must use the
  frontend development and UI acceptance agents when browser UI changes.

## Open Items

- Add concrete load/stress tooling such as k6, JMeter, Gatling, or wrk when a
  future requirement asks for executable high-concurrency tests.
- Add Playwright and axe browser acceptance tooling when the frontend reaches
  the shared test-harness setup stage.
- Use multi-agent parallel development inside a feature when slices are
  independent; use serial feature development when feature dependencies exist.

## Latest Verification Snapshot

- `app\mvnw.cmd -Dtest=OrderServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderControllerTests test`: 2 tests passed.
- `app\mvnw.cmd test`: 14 tests passed.
- `app\mvnw.cmd -Dtest=PaymentServiceTests test`: 4 tests passed.
- `app\mvnw.cmd -Dtest=PaymentControllerTests test`: 1 test passed.
- `app\mvnw.cmd -Dtest=OrderCancellationServiceTests test`: 3 tests passed.
- `app\mvnw.cmd -Dtest=OrderCancellationControllerTests test`: 1 test passed.
- `app\mvnw.cmd test`: 23 tests passed on `release/0.1.0` after TurInv-018.
- `harness\hooks\codex-stop-hook.ps1`: Stop Hook summary reports
  `Functional check passed` after Maven tests pass.

## Handoff Notes

- Select the next adopted item from `docs/stable/project-capability-catalog.md`
  before starting a new feature branch.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
