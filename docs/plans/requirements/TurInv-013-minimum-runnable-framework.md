# Requirement Development Start

Generated: 2026-07-15T17:11:18+08:00
Updated: 2026-07-15T17:35:00+08:00

## Requirement

根据项目背景搭建项目的最小可运行基础框架。

## Branches

- Task: `TurInv-013`
- Feature branch: `feature/TurInv-013-minimum-runnable-framework`
- Work branch: `work/TurInv-013-minimum-runnable-framework`
- Release branch: `release/0.1.0`

## Scope

Build the minimum runnable Java backend foundation for InventoryFlow:

- Spring Boot application under `app/`;
- Maven project metadata and local Maven runner;
- health endpoint at `GET /api/health`;
- package boundaries for product, inventory, order, payment, and ledger;
- tests proving context startup, health response, and package layout.

Out of scope:

- inventory freeze/release/deduction logic;
- order creation and state machine implementation;
- payment idempotency implementation;
- database persistence;
- inventory ledger persistence.

## Acceptance Criteria

- `app\mvnw.cmd test` passes.
- `app\mvnw.cmd package` produces a runnable jar.
- Running the jar and calling `GET /api/health` returns
  `{"status":"UP","service":"InventoryFlow"}`.
- The committed tree does not include local caches, IDE files, or build output.

## Design And Plan

- Design: `docs/design/TurInv-013-minimum-runnable-framework.md`
- Implementation plan:
  `docs/plans/TurInv-013-minimum-runnable-framework-implementation.md`

## Development Execution

- Default execution model: multi-agent parallel development.
- The coordinator decides task boundaries, assigns independent work to
  specialist agents, and performs integration plus final verification.
- Use one agent at a time only when work touches the same files, has strict
  sequencing dependencies, or cannot be validated independently.

## Verification

- RED: `app\mvnw.cmd test` failed before implementation because
  `HealthController` was missing.
- GREEN: `app\mvnw.cmd test` passed with 3 tests.
- Package: `app\mvnw.cmd package` passed.
- Runtime: started the jar on port `18080`; `GET /api/health` returned
  `{"status":"UP","service":"InventoryFlow"}`.
