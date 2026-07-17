# Context

- `docs/stable/project-direction.md`: high-concurrency and high-availability
  project goal.
- `docs/stable/project-capability-catalog.md`: selected R-021-01 as the highest
  value implementation-ready gap.
- `docs/standards/high-concurrency-testing.md`: H2 is insufficient for database
  specific lock/isolation claims.
- `app/src/main/java/.../InventoryRepository.java`: existing pessimistic write
  lock under verification.
- `app/src/main/java/.../OrderService.java`: real transactional order boundary.
- `docs/references/testcontainers-production-db-reference.md`: localized
  Spring/Testcontainers/PostgreSQL testing guidance.
- Official Spring Boot, Spring Framework, Testcontainers, and PostgreSQL
  documentation was researched and summarized locally.
