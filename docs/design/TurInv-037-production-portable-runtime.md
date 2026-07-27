# TurInv-037 Production Portable Runtime

## Decision

Ship a repository-owned Docker Compose production baseline. PostgreSQL is the
only runtime dependency. Spring Boot reads database and server settings from
environment variables; Flyway owns schema changes. Nginx serves the compiled
frontend and forwards `/api` to the backend on the private Compose network.

## Runtime Shape

```text
browser -> frontend (nginx:8080) -> backend (Spring Boot:18080) -> postgres
                                                     \-> named volume
```

The frontend is same-origin in the portable stack, avoiding development CORS
and preventing internal service names from reaching browsers. Compose health
conditions gate backend startup on PostgreSQL readiness and frontend startup
on backend health.

## Safety Boundaries

- Production profile uses PostgreSQL and `ddl-auto=validate`.
- Credentials come from `.env` or an explicitly supplied environment and are
  never committed.
- Containers use non-root runtime users and only the database receives a
  persistent volume.
- TLS, backups, secret rotation, ingress policy, and capacity sizing remain
  deployment-owner responsibilities and are documented as release blockers for
  a real internet-facing deployment.
