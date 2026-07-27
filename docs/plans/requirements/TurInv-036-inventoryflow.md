# Requirement Development Start

Generated: 2026-07-17T17:26:25.0867478+08:00

## Requirement

为InventoryFlow建立超时、重试、降级、健康检查和恢复契约，覆盖依赖失败、重试风暴、部分恢复和可观测状态

## Branches

- Feature branch: feature/TurInv-036-timeout-retry-recovery-contracts
- Work branch: work/TurInv-036-timeout-retry-recovery-contracts
- Current branch after command: work/TurInv-036-timeout-retry-recovery-contracts
- Initial branch: release/0.1.0

## Resolution

- Resolution reason: new feature branch
- Feature hint: 为InventoryFlow建立超时、重试、降级、健康检查和恢复契约，覆盖依赖失败、重试风暴、部分恢复和可观测状态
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

InventoryFlow currently exposes only an application health response and has no
shared contract for transient external dependency failures. Future payment,
inventory, or callback integrations could otherwise retry indefinitely, create
retry storms, or fail without an observable recovery state.

### Scope

- A reusable synchronous resilience executor for one named dependency.
- Bounded retry attempts with configurable delay.
- Circuit states `CLOSED`, `OPEN`, and `HALF_OPEN`.
- Failure threshold and cooldown recovery behavior.
- A stable status snapshot suitable for health/metrics adapters.
- Deterministic unit tests for success, retry exhaustion, open circuit, and
  half-open recovery.

### Non-goals

- No database retry or transaction replay.
- No distributed circuit state, Redis, MQ, service mesh, or deployment change.
- No automatic retries for non-idempotent InventoryFlow business commands.
- No real external payment or inventory provider integration in this slice.

### Acceptance Criteria

1. Given a transient failure and remaining attempts, when a dependency call is
   executed, then the executor retries at most `maxAttempts` and returns the
   first successful result.
2. Given repeated terminal failures, when the configured failure threshold is
   reached, then the circuit becomes `OPEN` and subsequent calls fail fast
   without invoking the dependency.
3. Given an open circuit whose cooldown has elapsed, when the next call is
   executed, then exactly one probe is allowed; success closes the circuit and
   failure reopens it.
4. Given any executor state, when a status snapshot is requested, then it
   reports dependency name, state, attempts, consecutive failures, and the
   next probe time without exposing exception details or secrets.
5. The existing inventory, order, payment, and ledger invariants remain
   unchanged because the executor is not wired into business transactions.

### Readiness

`ready`: the acceptance criteria are observable through deterministic unit
tests and the design deliberately isolates the new capability from current
business flows.

## Implementation Update

- Added the `resilience` package with validated policy, timeout-aware bounded
  executor, three-state circuit, safe snapshot, and generic unavailable errors.
- Added 12 focused tests and the full suite now reports 35 passing tests.
- Java syntax/style and compile checks pass.
- Functional acceptance passed: all five acceptance criteria are covered by
  focused tests and the unchanged business suite; UI acceptance is not
  applicable because no browser behavior changed.
- Self-learning review completed; the Maven wrapper comma-selector failure was
  persisted in the PowerShell safety skill and learning-signal registry.
- The first focused command exposed a PowerShell comma-argument parsing issue;
  subsequent verification used quoted single-test selectors and the wrapper
  without comma-separated selectors. This task does not modify the wrapper.
