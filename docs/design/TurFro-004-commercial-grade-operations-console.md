# TurFro-004 Commercial Operations Console

## Design Direction

InventoryFlow uses a high-density real-time operations console rather than a
documentation-style dashboard. The visual system pairs a dark navigation rail
with a light data workspace, restrained teal/amber/coral status colors, serif
display numbers, and compact sans-serif operational labels.

## Interaction Model

- Selecting an inventory row updates the active product context and refreshes
  the operation form.
- Selecting an order updates the payment and cancellation context.
- Order filters switch between all, unpaid, paid, and cancelled queues.
- The audit trail can collapse to keep attention on active operations.
- Navigation scrolls to the relevant live section and maintains an active state.
- Loading, success, error, empty, disabled, and reduced-motion states remain
  visible and usable.

## Scope Boundary

The feature keeps the existing React/Vite and plain-CSS stack. It does not add
Tailwind, shadcn/ui, routing, or a marketing surface. Business actions still
use the existing InventoryFlow API and do not use client-side fake state as a
source of truth.

## Acceptance

- Desktop and mobile layouts remain scannable without clipped controls.
- Keyboard focus and accessible names are present for interactive controls.
- Inventory selection, order selection, filtering, audit collapse, and API
  actions have automated coverage where the current test harness permits.
- `npm run typecheck`, `npm test`, `npm run build`, frontend standards, and
  Impeccable detector checks pass.
- Playwright desktop/mobile flows and axe WCAG checks pass.
- Release status: merged into `release/0.1.0` after work and feature review.
