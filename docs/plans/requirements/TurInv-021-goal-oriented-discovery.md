# TurInv-021 Goal-Oriented Discovery

## Status

`adopted-as-exploration-process`; no product implementation is authorized by
this document. Candidate requirements must pass the value gate individually.

## Project Goal

Demonstrate a production-shaped inventory and order consistency system that
preserves accurate state and auditable inventory changes under concurrency,
retries, partial failure, and component failure.

## Impact Map

| Goal | Actor | Desired impact | Candidate deliverable |
| --- | --- | --- | --- |
| Preserve inventory/order truth | Order API client | Repeated or concurrent requests produce one valid outcome | Idempotent command and concurrency contract |
| Preserve inventory/order truth | Operator/support engineer | Explain and reconcile every stock change | Reconciliation and audit query capability |
| Preserve service availability | Platform/operator | Detect, isolate, and recover from dependency failure | Health, timeout, retry, degradation, and recovery behavior |
| Provide credible engineering evidence | Developer/tester | Reproduce production-like limits and failures | Database, load, soak, spike, and fault test suites |
| Make the system usable | Inventory operator | Safely inspect and operate inventory/order flows | Operator UI and browser acceptance suite |

## Initial Capability Gaps

| ID | Candidate requirement | Value type | Extreme cases | Discovery decision |
| --- | --- | --- | --- | --- |
| R-021-01 | Production-equivalent database lock/isolation verification | engineering validation | deadlock, timeout, rollback, retry | adopt for research |
| R-021-02 | Load, stress, soak, spike, and fault test tooling | market/problem evidence + validation | saturation, slow dependency, node loss | adopt for research |
| R-021-03 | Reconciliation and repair workflow for inventory/ledger drift | industry problem + auditability | duplicate/missing ledger, partial commit | needs-research |
| R-021-04 | Explicit timeout, retry, degradation, health, and recovery contracts | reliability capability | retry storm, split dependency, recovery replay | adopt for research |
| R-021-05 | Operator UI with API, accessibility, and browser acceptance evidence | user workflow value | stale view, duplicate action, permission error | needs-research |
| R-021-06 | Security, authorization, sensitive-data, and audit verification | production readiness | replay, privilege escalation, log leakage | adopt for research |
| R-021-07 | Quantified InventoryFlow commercial revenue and ROI | current project finance | none | reject: out of scope |

`adopt for research` means the topic enters the discovery backlog; it does not
authorize implementation. Only a later record with candidate-specific market
or industry evidence may become an implementation requirement.

## Evidence Register

| Claim | Local source summary | Confidence | Use |
| --- | --- | --- | --- |
| Inventory record accuracy matters for real-time stock visibility and reliable fulfillment | `docs/references/requirements-engineering-reference.md` | medium | motivates reconciliation research |
| Requirements engineering should define lifecycle information items and processes | `docs/references/requirements-engineering-reference.md` | high | defines discovery artifact quality |
| Goal/actor/impact/deliverable links expose unjustified feature work | `docs/references/requirements-engineering-reference.md` | high | value gate and prioritization |
| Requirements need links to verification and validation evidence | `docs/references/requirements-engineering-reference.md` | high | traceability contract |

Market claims that affect prioritization must be refreshed per candidate; the
register is not a substitute for candidate-specific research.

## Value Gate Record

For each item promoted beyond this list, record industry evidence and its URL,
the project capability it validates, a measurable success indicator, expected
complexity, dependencies, and the cost of deferring it. Do not use a generic
claim such as “improves quality” as evidence.

## Acceptance Shape

Adopted items must be rewritten as independently testable requirements. Use:

```text
WHEN <trigger and conditions> THE SYSTEM SHALL <observable result>.
```

Also include Given/When/Then scenarios for concurrency, retries, partial
failure, recovery, security abuse, and operator-visible behavior where relevant.

## Traceability

Every adopted item must link goal -> impact -> requirement -> design -> code ->
test -> functional/UI acceptance -> release evidence. Unlinked candidates stay
in `needs-research` or `defer` status.

## Research Basis

The methods are summarized in the local reference
`docs/references/requirements-engineering-reference.md`. External source
details are maintained there so agents do not need network access during normal
execution.

## Latest Exploration: 2026-07-17

The current release baseline now includes the inventory/order lifecycle,
production-equivalent database locking evidence, conservative API load/stress
baselines, and a browser-verified operator console. The active `TurFro-004`
work branch is therefore a completion gate, not a reason to open another
feature in parallel.

| Rank | Candidate | Decision | Reason and next condition |
| --- | --- | --- | --- |
| 1 | R-021-04 timeout, retry, degradation, health, and recovery contracts | adopt after current feature release | Highest reliability leverage; define API contracts and failure injection before implementation. |
| 2 | R-021-06 authorization, sensitive-data, and audit verification | needs-research | Important production boundary; first map actors, permissions, and data classification. |
| 3 | R-021-03 inventory/ledger reconciliation and repair | needs-research | High audit value, but repair authority and drift evidence must be specified before code. |
| 4 | R-021-05 operator UI and browser acceptance | in-progress | Implemented on `TurFro-004`; retain browser evidence and promote through feature/release review. |

The next new feature after `TurFro-004` reaches `release/0.1.0` should be
R-021-04, with bounded local failure scenarios and no claim of production
availability until deployment-level evidence exists.
