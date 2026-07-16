# Task

## User Request

Start and implement the project基础功能 for InventoryFlow after splitting the
work into multiple features. The confirmed first feature is the product and
inventory foundation.

## Acceptance Criteria

- Persist product and inventory data.
- Initialize inventory with available quantity and zero frozen quantity.
- Reject duplicate SKU and negative initial quantity.
- Expose create and read APIs.
- Preserve non-negative inventory invariants.
- Run Java tests and harness checks.

## Non-Goals

- Order creation and stock freezing.
- Payment confirmation and deduction.
- Cancellation and stock release.
- Ledger persistence.
