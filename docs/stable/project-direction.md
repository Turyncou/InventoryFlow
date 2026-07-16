# Project Direction

InventoryFlow is an inventory and order consistency system for realistic
business scenarios.

## Business Scope

InventoryFlow manages the core lifecycle around:

- product inventory;
- order creation;
- payment confirmation;
- order cancellation;
- inventory ledger tracking.

## Production Problems

The project focuses on problems that commonly appear in production systems:

- inventory overselling during concurrent order creation;
- duplicate inventory deduction caused by repeated payment processing;
- inconsistent order states after partial failures or illegal transitions;
- repeated payment callback notifications from external payment channels;
- missing audit evidence for inventory changes.

## Reliability Goals

InventoryFlow must keep inventory changes and order states accurate and
reliable across the full order lifecycle.

The system direction is high-concurrency and high-availability oriented. Design
choices should avoid single-process assumptions, hidden global state, and
non-idempotent side effects. Business operations that touch inventory, order
state, payment callbacks, or ledger records must be safe under concurrent
requests and repeated external notifications.

Every inventory freeze, deduction, and release must be traceable through a
complete inventory ledger. The ledger is a first-class business capability: it
supports troubleshooting, business audit, reconciliation, and data recovery.

## Scope Boundary

InventoryFlow is not a generic e-commerce platform. Catalog browsing,
marketing, fulfillment, and customer-facing commerce features are out of scope
unless they directly support inventory, order, payment, or ledger consistency.
