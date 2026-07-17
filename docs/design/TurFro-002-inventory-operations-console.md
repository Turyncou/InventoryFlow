# TurFro-002 Inventory Operations Console

## Decision

Create a durable React + TypeScript + Vite frontend foundation. The first
screen is an operator console, not a disposable static mockup. Feature code is
organized under `frontend/src`, with API calls isolated in `src/api` and
domain-facing types in `src/types.ts`.

## UI Direction

The visual direction is a high-density warehouse control room: deep ink
navigation, paper-toned work surfaces, and teal, amber, and coral signals for
stable, attention, and failure states. The layout is responsive and uses
semantic controls with visible focus states.

## API Contracts

- `GET /api/products/{sku}/inventory` refreshes inventory.
- `POST /api/orders` creates and freezes an order with `{ sku, quantity }`.
- `POST /api/payments/confirm` confirms payment with `{ orderId, paymentId }`.
- `POST /api/orders/{orderId}/cancel` cancels an order and releases stock.

## Acceptance Criteria

- `npm run dev` starts a maintainable frontend application.
- `npm run build`, `npm run typecheck`, and `npm test` pass.
- Inventory, order, payment, cancellation, and ledger states are scannable.
- Loading, success, validation error, backend error, and recovery states are
  visible without exposing stack traces or secrets.
- Desktop and mobile layouts remain usable; keyboard focus and accessible names
  are present.
- Frontend standard checks pass before the work MR.

## Non-Goals

Authentication, production deployment, real-time push updates, and a complete
operator permission model remain separate requirements.
