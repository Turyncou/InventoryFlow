# Production Readiness Checklist

This checklist separates repository evidence from deployment-environment work.
Passing local tests does not authorize a production release by itself.

## Required Before Production

- [ ] Terminate TLS at the ingress or load balancer; redirect plain HTTP and
      verify certificate renewal.
- [ ] Store database credentials, signing keys, and external service secrets in
      a secret manager. Do not commit `.env.production` or real credentials.
- [ ] Configure PostgreSQL backups, point-in-time recovery, restore drills, and
      a documented recovery owner and RPO/RTO.
- [ ] Configure centralized logs, metrics, traces, dashboards, and alerts for
      health, latency, error rate, database saturation, pool exhaustion, and
      rejected traffic.
- [ ] Run multiple backend instances behind the production ingress and verify
      health-based removal, recovery, rate limiting, and graceful shutdown.
- [ ] Record a capacity objective with peak RPS, latency/error SLOs, traffic
      window, concurrency, and recovery expectations. A laptop baseline is not
      proof of ten-million-request capacity.
- [ ] Define authentication, authorization, audit access, CORS, input limits,
      and abuse/rate-limit policy for every externally reachable endpoint.
- [ ] Do not treat credentials embedded in a browser bundle as production
      identity security; use a TLS-protected gateway or external identity
      provider for real users.
- [ ] Test database migration forward, rollback or restore procedure, and
      application rollback compatibility before the release.

## Repository Evidence

- `app\\mvnw.cmd test` passes.
- Frontend typecheck, unit tests, build, Playwright, and axe checks pass.
- Production smoke defaults to a read-only health check. Business-flow writes
  require `-RunBusinessFlow` and an isolated non-production database.
- PostgreSQL concurrency and traffic-governance baselines pass within bounded
  local objectives; retain their output with the release evidence.
- API security baseline enforces public health, authenticated business access,
  operator-only mutations, and fail-closed production credential variables.

The deployment owner must attach evidence for every checked item before
approving a release merge.
