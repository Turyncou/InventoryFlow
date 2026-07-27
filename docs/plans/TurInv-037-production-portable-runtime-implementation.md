# TurInv-037 Implementation Plan

## Tasks

1. Add production configuration and a versioned PostgreSQL schema migration.
2. Add multi-stage backend and frontend images with health checks and non-root
   runtime users.
3. Add a standalone Compose file, environment template, Nginx routing, and a
   portable smoke script.
4. Update README and the visual guide with portable deployment and operational
   boundaries.
5. Run Maven, frontend, production-database, Compose smoke, security, and
   documentation verification before MR review.

## TDD/Verification Order

- Add configuration and migration assertions before runtime files.
- Build both images before starting Compose.
- Run the smoke flow against the running stack, then recreate PostgreSQL and
  verify data persistence.
- Record host limitations separately from application failures.
