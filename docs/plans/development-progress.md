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
  `TurInv-030`, production database verification through `TurInv-031`, and
  conservative server API load/stress baselines through `TurInv-032`, and the
  commercial-grade operator console with Playwright/axe browser acceptance
  through `TurFro-004`. TurInv-036 adds bounded timeout, retry, circuit,
  recovery, and safe snapshot contracts. TurInv-037 adds the portable
  PostgreSQL/Flyway Docker Compose production runtime baseline. TurInv-039
  through TurInv-043 add traffic governance, production database cleanup, and
  production risk hardening. TurInv-044 adds the release documentation
  contract and its pre-push gate.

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
| `TurInv-032` | `server-api-load-stress-testing` | merged into `release/0.1.0`; merged branches deleted |
| `TurFro-004` | `commercial-grade-operations-console` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-036` | `timeout-retry-recovery-contracts` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-037` | `production-portable-runtime` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-038` | `high-concurrency-high-availability-goal` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-039` | `million-scale-traffic-governance-goal` | implemented; released to `release/0.1.0` |
| `TurInv-040` | `multi-instance-traffic-governance-baseline` | implemented; released to `release/0.1.0` |
| `TurInv-041` | `traffic-governance-acceptance-script-fix` | implemented; released to `release/0.1.0` |
| `TurInv-042` | `production-db-test-cleanup` | implemented; released to `release/0.1.0` |
| `TurInv-043` | `production-risk-hardening` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-044` | `release-documentation-sync` | merged into `release/0.1.0`; merged branches deleted |
| `TurInv-045` | `api-authentication-authorization` | implemented; ready for release MR from `feature/TurInv-045-api-authentication-authorization` |
| `TurInv-047` | `codex-project-memory` | opt-in harness baseline for `release/0.1.0`; formal hidden suite pending |

## Current Active Feature

- `TurInv-045` is feature-complete after development MR review, functional
  verification, and self-learning review; it is awaiting release MR review.

## Current Work Summary

- The product foundation is complete on `release/0.1.0`: product inventory,
  order creation/freeze, payment confirmation/deduction, cancellation/release,
  and ledger tracking.
- Current workflow update makes high-concurrency/high-availability testing
  explicit: deterministic concurrency tests, load/stress/soak/spike/fault
  testing, and production-equivalent database verification when required.
- Frontend work now has a dedicated `TurFro-###` task prefix and must use the
  frontend development and UI acceptance agents when browser UI changes.
- TurFro-004 is released with a real-time operations-console layout, linked
  inventory/order actions, filters, collapsible audit history, responsive
  navigation, and passing Playwright desktop/mobile plus axe scans.
- TurInv-036 explicitly excludes database recovery, distributed state, and
  deployment topology from the first resilience slice.
- TurInv-036 is isolated under `app/.../resilience/`; 12 focused tests and the
  full 35-test suite pass. It is not yet wired to a real provider.
- TurInv-037 adds a PostgreSQL/Flyway production profile, Docker Compose
  runtime, non-root containers, Nginx API proxy, and portable smoke test; it is
  released and its short branches were deleted.
- Every release now requires synchronized README, visual guide, progress, and
  capability-catalog documentation; release pushes enforce the user-facing
  README/HTML baseline markers.
- TurInv-044 documents the release-facing project description contract and
  verifies the README and visual guide before a release push.
- TurInv-047 adds worktree-local Session history, Turn candidate generation,
  independent review, and on-demand retrieval of approved memory.

## Open Items

- Extend load/stress tooling with soak, spike, or fault profiles only when a
  future requirement supplies a bounded local objective and acceptance criteria.
- Keep Playwright and axe browser acceptance evidence current for frontend
  changes; generated reports stay local under `frontend/playwright-report/` and
  `frontend/test-results/`.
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
- `harness\testing\run-server-load-test.ps1 -Profile smoke|load|stress`:
  all three local k6 profiles passed with 0% HTTP and workflow errors.
- `app\mvnw.cmd test`: 23 tests passed after TurInv-032.
- `app\mvnw.cmd test`: 35 tests passed for TurInv-036.
- `harness\hooks\java-syntax-style-agent.ps1 -Compile`: Java style and compile
  checks passed for TurInv-036.

## Handoff Notes

- After release, select the next candidate from
  `docs/stable/project-capability-catalog.md`.
- Use `docs/harness/git-branching-policy.md` for branch and task-number rules.
