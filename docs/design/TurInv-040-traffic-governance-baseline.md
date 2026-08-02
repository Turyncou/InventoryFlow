# TurInv-040 Traffic Governance Baseline

## Design Intent

Provide a portable local proof of traffic governance for multiple InventoryFlow
backend instances. The proof must make routing behavior and overload behavior
observable without selecting a cloud provider, Kubernetes, or a commercial
gateway.

## Boundaries

- Ingress owns routing, passive health exclusion, request limits, and proxy
  timeouts.
- The application owns cheap liveness/readiness signals and must not pretend
  that liveness means dependency readiness.
- The load profile owns traffic generation and evidence collection; it must
  report local resource limits and bounded objectives.
- Business services and inventory transactions remain unchanged unless a
  health or overload contract is required for correctness.

## Proposed Verification Shape

1. Add a compose profile that can run two independently identifiable backend
   instances behind the project ingress.
2. Make the routing policy configurable for weight and connection behavior,
   with a deterministic default suitable for local verification.
3. Add a bounded load profile that records total requests, per-instance
   distribution, latency, HTTP errors, overload responses, and recovery time.
4. Stop or make one backend unhealthy during the profile, verify new traffic is
   excluded from it, then restore it and verify recovery.
5. Keep the default developer startup path unchanged; the profile is explicit
   and must not require another repository's container or service.

## Acceptance Evidence

The implementation is ready for MR only when the profile starts, the routing
distribution is within its documented tolerance, health exclusion and recovery
are demonstrated, overload behavior is bounded, and existing Java tests plus
the project load smoke test pass. The result is a local capacity baseline, not
a ten-million-request throughput claim.

## Deferred Decisions

Cloud load balancers, service meshes, Kubernetes HPA, distributed rate-limit
stores, and multi-region routing require a separate requirement after this
contract is proven and the deployment target is chosen.
