# Task

## User Request

InventoryFlow project direction now emphasizes high concurrency and high
availability, so testing must include pressure and other tests dedicated to
high-concurrency systems.

## Acceptance Criteria

- Define what high-concurrency and high-availability verification means for
  InventoryFlow.
- Ensure testing guidance covers load, stress, soak, spike, fault recovery, and
  performance regression testing where relevant.
- Route future Java and release-readiness work to the new verification
  standard.
- Update the testing agent so review and test planning include these concerns.

## Non-Goals

- Do not add executable k6, JMeter, Gatling, or wrk scripts in this task.
- Do not change Java business behavior.
