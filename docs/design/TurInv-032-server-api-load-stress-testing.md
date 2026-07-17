# TurInv-032 Server API Load And Stress Testing

## Decision

Add a local k6-based API workload harness for the existing Spring Boot service.
The harness is test-only and runs through the official Grafana k6 Docker image;
it does not add runtime dependencies or change business behavior.

## Workloads

- `smoke`: short endpoint and workflow confidence check.
- `load`: concurrent inventory reads, order creation, payment confirmation with
  duplicate replay, and cancellation.
- `stress`: ramping virtual users to expose saturation and error boundaries.

Every profile creates a unique high-capacity inventory fixture, uses explicit
HTTP status checks, and applies thresholds for failed requests, check success,
workflow errors, and p95 latency. The target defaults to
`http://host.docker.internal:18080`; production targets must be supplied
explicitly and are out of scope for local runs.

The profiles are intentionally conservative for a developer laptop. `load`
uses at most 14 concurrent VUs for 20 seconds; `stress` ramps to at most 43
concurrent VUs for 40 seconds. These are repeatability baselines, not capacity
limits, saturation points, or production SLO evidence.

## Commands

```powershell
powershell -File harness/testing/run-server-load-test.ps1 -Profile smoke
powershell -File harness/testing/run-server-load-test.ps1 -Profile load
powershell -File harness/testing/run-server-load-test.ps1 -Profile stress
```

The target Spring Boot service must already be running. A missing service or
unavailable k6 image is a failed verification, not a skipped test.

## Boundaries

This feature establishes reproducible API load/stress tooling and baseline
thresholds. It does not claim a production capacity limit, add distributed
load generation, implement fault injection, or define final SLOs.
