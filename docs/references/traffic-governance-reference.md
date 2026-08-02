# Traffic Governance Reference

This is a local summary used by TurInv-040. It records reusable principles,
not a commitment to a vendor or deployment platform.

## Source Register

| Source | Publisher | Retrieved | Reusable claim | Confidence |
| --- | --- | --- | --- | --- |
| Using nginx as HTTP load balancer | NGINX | 2026-08-02 | Round-robin, least-connected, and weighted distribution are distinct policies; health checks and monitoring affect fault-tolerant routing. | High |
| Configure Liveness, Readiness and Startup Probes | Kubernetes project | 2026-08-02 | Readiness should control whether an instance receives traffic; liveness and readiness have different failure consequences. | High |
| Horizontal Pod Autoscaling | Kubernetes project | 2026-08-02 | Capacity changes should be driven by observable metrics and bounded scaling behavior, not by CPU alone by assumption. | High |

## Project Adaptation

InventoryFlow will first verify the vendor-neutral contract locally: healthy
instances receive traffic, unhealthy instances are excluded, weights are
observable, overload is rejected or delayed within a bound, and a load profile
reports request distribution, latency, errors, and recovery. Kubernetes or
cloud-specific manifests remain deferred until the contract is proven.
