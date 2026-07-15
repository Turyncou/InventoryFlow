# InventoryFlow Engineering Harness Overview

The InventoryFlow Engineering Harness is the project-specific operating structure that helps an agent build and verify the InventoryFlow Java application.

InventoryFlow itself is an inventory and order consistency system for realistic
business scenarios. It manages inventory, order creation, payment confirmation,
cancellation, and inventory ledger tracking.

It is not a standalone generic platform. Generic pieces may be reused elsewhere, but the valuable parts of this harness are tied to InventoryFlow:

- Domain invariants.
- Order and inventory state rules.
- Verification commands.
- Failure attribution categories.
- Context selection rules.
- Episode records for agent work.

## Harness Goal

The harness should make agent work more reliable by turning ambiguous engineering work into an auditable loop:

```text
task -> context -> plan -> implementation -> verification -> failure attribution -> report
```

## What The Harness Demonstrates

The harness should show that an agent can handle non-trivial backend problems with project-specific guidance:

- Concurrent inventory reservation without overselling.
- Idempotent payment callback handling.
- Legal order state transitions.
- Inventory ledger consistency.
- Test-backed verification and failure analysis.

## Harness Responsibilities

The harness defines where agents get context, which constraints matter, which commands verify correctness, and how work is recorded.

The Java application under `app/` is the product being generated and maintained. The harness documents and scripts explain how agent work should happen around that product.

See `docs/stable/project-direction.md` for the durable business direction.

