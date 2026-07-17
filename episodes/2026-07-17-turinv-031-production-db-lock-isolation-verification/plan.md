# Plan

- Record exploration decision and candidate traceability.
- Add PostgreSQL/Testcontainers test dependencies and profile.
- Add a deterministic concurrent order test against PostgreSQL.
- Support an explicit fallback only for the repository-owned PostgreSQL
  container, without H2 substitution or cross-project database reuse.
- Run default Maven tests and production-db verification.
- Perform functional review, self-learning, and capability-pool audit.
