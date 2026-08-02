# Project Direction

InventoryFlow is an inventory and order consistency system for realistic
business scenarios.

## Project Goal

InventoryFlow is intended to be a high-concurrency, high-availability
inventory and order consistency system. It must preserve business correctness
under concurrent requests, repeated notifications, dependency timeouts,
partial failures, and instance restarts while remaining portable to a real
production-like runtime.

The project is successful when it can demonstrate, with production-equivalent
tests and observable evidence, that inventory, order state, payment effects,
and ledger records remain consistent; that failures degrade and recover within
defined boundaries; and that operators can detect, diagnose, and replay the
relevant evidence without guessing.

The target scale includes million-scale traffic scenarios. This means the
system must define how traffic is admitted, distributed, throttled, isolated,
and recovered across multiple runtime instances. "Ten million visits" is a
capacity-planning scenario, not a claim that one laptop or one process can
serve ten million requests.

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

Design choices must avoid single-process assumptions, hidden global state, and
non-idempotent side effects. Business operations that touch inventory, order
state, payment callbacks, or ledger records must be safe under concurrent
requests and repeated external notifications. Availability mechanisms must
define timeout, retry, degradation, recovery, and observability behavior rather
than silently hiding failures.

## Goal Outcomes

- **Concurrency correctness:** no overselling, duplicate deduction, or illegal
  state transition under concurrent execution.
- **Availability resilience:** bounded failure behavior, restart recovery, and
  explicit health/readiness signals for runtime dependencies.
- **Operational evidence:** ledger, logs, metrics, traces, and test artifacts
  support diagnosis and recovery.
- **Portable verification:** the same core flow can be exercised locally with
  a production-equivalent database and a repeatable runtime package.
- **Traffic governance at scale:** ingress and service layers must support
  health-aware routing, weighted distribution, rate limits, backpressure,
  overload isolation, and measurable capacity planning for ten-million-visit
  scenarios. Formal targets must state the time window, peak RPS, latency,
  error-rate, and recovery objectives.

Every inventory freeze, deduction, and release must be traceable through a
complete inventory ledger. The ledger is a first-class business capability: it
supports troubleshooting, business audit, reconciliation, and data recovery.

## Scope Boundary

InventoryFlow is not a generic e-commerce platform. Catalog browsing,
marketing, fulfillment, and customer-facing commerce features are out of scope
unless they directly support inventory, order, payment, or ledger consistency.
