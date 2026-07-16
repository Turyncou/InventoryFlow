# Task

User provided the durable business background for InventoryFlow.

## Acceptance Criteria

- Treat InventoryFlow as a realistic inventory and order consistency system.
- Persist scope around inventory, order creation, payment confirmation,
  cancellation, and inventory ledger tracking.
- Make production problems explicit: oversell, duplicate deduction, inconsistent
  order state, repeated payment callback effects, and missing audit evidence.
- Route future agents to this direction before product behavior work.

## Non-Goals

- Do not change Java application behavior.
- Do not change branch, sandbox, or hook policy.
