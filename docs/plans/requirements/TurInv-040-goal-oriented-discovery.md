# TurInv-040 Goal-Oriented Discovery

## Goal Tree

- Goal: remain correct and available under high concurrency and large traffic.
  - Outcome: traffic is admitted and distributed across healthy instances.
    - Capability: health-aware routing, weighted allocation, rate limits,
      backpressure, overload isolation, and measurable capacity evidence.

## Impact Map

| Goal | Actor | Impact | Candidate deliverable |
| --- | --- | --- | --- |
| Preserve availability at scale | ingress/operator | unhealthy or overloaded instances stop amplifying failure | portable multi-instance runtime profile and routing policy |
| Make capacity claims credible | tester/operator | distribution and SLO evidence can be reproduced locally | bounded k6 profile and report |

## Candidate Evaluation

| Candidate | Decision | Reason |
| --- | --- | --- |
| Portable multi-instance routing baseline | adopt | Directly follows the new goal and can be verified without a cloud account. |
| Local bounded rate limiting and overload response | adopt | Prevents a single overloaded dependency from consuming all capacity. |
| Provider-specific Kubernetes autoscaling | defer | Valuable, but platform choice and production topology are not fixed. |
| Ten-million-request laptop benchmark | reject | It would confuse aggregate planning with a meaningful single-machine limit. |
| Full commercial traffic-management platform | needs-research | Cost and operational complexity exceed the current experimental boundary. |

## Adopted Requirement

When a local multi-instance profile is running, the system shall route only to
healthy instances, honor configured weights within a documented tolerance, and
expose enough evidence to compare expected and observed distribution. When an
instance becomes unhealthy, new traffic shall be excluded from it and the
remaining capacity shall continue within the bounded test objective. When the
admission budget is exhausted, the system shall return a documented overload
response or apply bounded backpressure without violating business invariants.

## Acceptance Criteria

1. A repeatable local profile starts at least two backend instances behind the
   project ingress without using another project or external shared container.
2. The profile verifies health exclusion, configured weighted distribution,
   bounded overload behavior, and recovery after an instance returns healthy.
3. The report includes time window, target/observed request rate, distribution,
   latency, error rate, and recovery time; it does not claim ten-million local
   throughput.
4. Existing inventory, order, payment, ledger, and idempotency invariants are
   unchanged and their relevant tests remain passing.

## Non-Goals And Risks

- No Kubernetes, cloud load balancer, CDN, service mesh, or vendor lock-in.
- No business API redesign unless required to expose a health or overload
  contract.
- Docker Desktop resource limits may make the test objective smaller than a
  production target; the report must state the local limits.

## Traceability

`project-direction.md` -> `TurInv-040` -> routing/runtime design -> local load
profile -> functional and resilience acceptance -> release evidence.
