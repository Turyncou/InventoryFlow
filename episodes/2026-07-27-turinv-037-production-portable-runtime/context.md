# Context

- Baseline release: `release/0.1.0`.
- Existing application default remains H2 for unit tests; `prod` uses
  PostgreSQL, Flyway, and `ddl-auto=validate`.
- Runtime topology is PostgreSQL -> Spring Boot -> Nginx frontend/API proxy.
- Required deployment documents: README, visual guide, design, and requirement
  plan.
