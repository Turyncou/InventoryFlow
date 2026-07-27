# Requirement Development Start

Generated: 2026-07-27T16:56:19.5884880+08:00

## Requirement

完成真实环境的搭建，实现为可移植运行的项目，可直接用于生产

## Branches

- Feature branch: feature/TurInv-037-production-portable-runtime
- Work branch: work/TurInv-037-production-portable-runtime
- Current branch after command: work/TurInv-037-production-portable-runtime
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: production-portable-runtime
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

## Requirement Analysis

### Problem

The repository currently runs with an in-memory H2 database and separate local
development commands. It cannot be moved to another host with a repeatable
database, backend, frontend, health check, or configuration contract.

### Scope

- A PostgreSQL-backed production Spring profile with externalized environment
  configuration and schema migration.
- Reproducible multi-stage backend and frontend container images.
- A project-owned production compose stack with PostgreSQL, backend, and an
  Nginx-served frontend/API reverse proxy.
- Health/readiness checks, non-root containers, persistent database storage,
  bounded resource defaults, and startup/shutdown documentation.
- Portable smoke verification that proves the stack starts and core API flow
  works on a clean Docker host.

### Non-goals

- No cloud-provider-specific infrastructure, TLS certificate issuance, DNS,
  backups, autoscaling, secrets manager, or disaster-recovery guarantee.
- No claim that a laptop compose run proves production capacity.
- No change to business invariants or automatic retries for non-idempotent
  commands.

### Acceptance Criteria

1. A clean host with Docker Compose can start the complete stack from documented
   commands without Maven, Node.js, or another project directory.
2. The backend uses PostgreSQL in the production profile and fails fast when
   required credentials are absent; schema creation is migration-controlled.
3. The frontend is served by Nginx and proxies `/api` to the backend without
   exposing development-only Vite configuration.
4. Backend and frontend containers run as non-root users, expose health checks,
   and preserve PostgreSQL data through container recreation.
5. A documented smoke test creates inventory, creates an order, confirms
   payment, and verifies health using the portable stack.
6. Existing Maven, frontend, and production-database tests remain passing.

### Readiness

`ready`: the repository has both applications and production-equivalent
PostgreSQL tests, but lacks a portable runtime boundary. The acceptance
criteria are observable locally with Docker Compose.

## Implementation Update

- Added Flyway-controlled PostgreSQL schema and a `prod` Spring profile with
  externalized credentials and `ddl-auto=validate`.
- Added multi-stage backend/frontend images, non-root runtime users, Nginx
  same-origin API proxy, Compose health conditions, and a named PostgreSQL
  volume.
- Added `harness/deployment/run-production-smoke.ps1` and verified health,
  inventory creation, order creation, payment confirmation, and PostgreSQL
  persistence after container restart.
- Maven 35 tests, frontend typecheck, 2 frontend tests, frontend build, and
  Compose config validation pass. Docker images built successfully using the
  project Maven mirror.
- Fixed two build/runtime issues found during verification: frontend Docker
  workdir for `npm ci`, and Alpine IPv6 `localhost` health-check resolution.

## Functional Acceptance

- Passed: clean Compose build produced both project images using the vendored
  Maven mirror configuration.
- Passed: PostgreSQL, backend, and frontend containers reached healthy state;
  backend and frontend ran as the `inventoryflow` non-root user.
- Passed: production smoke created inventory, created an order, confirmed
  payment, and verified `/api/health` through the Nginx public port.
- Passed: a product remained readable after restarting the PostgreSQL
  container, proving the named volume is active.
- Passed: existing Maven and frontend checks remained green.
- Deferred by design: TLS, external secret management, backups, monitoring,
  autoscaling, and capacity certification require the target deployment.
