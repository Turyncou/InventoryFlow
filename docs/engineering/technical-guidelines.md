# Technical Guidelines

The Java application lives under `app/`.

## Expected Stack

- Java 17
- Spring Boot 3
- Maven
- JUnit 5
- H2 for tests
- PostgreSQL-compatible schema decisions where practical

Use Spring Data JPA unless a later project decision explicitly switches to MyBatis.

## MVP Infrastructure Boundary

Do not introduce unnecessary distributed infrastructure in the MVP:

- No Redis unless a later spec requires it.
- No MQ unless a later spec requires it.
- No Seata or full microservice split in the MVP.

The MVP should model distributed-system-like problems inside a single Spring Boot application so the harness can focus on correctness, tests, and failure attribution.

## Consistency Strategy

Prefer database-backed consistency:

- Conditional update for inventory freeze.
- Unique payment identifier or callback log for idempotency.
- Transactional service methods for order/inventory consistency.
- Explicit inventory ledger writes in the same business transaction.

## Code Organization

Use clear package boundaries:

```text
inventoryflow
  product
  inventory
  order
  payment
  ledger
  common
```

Keep business logic in services. Controllers should validate request shape and delegate.

## Java Coding Standard

Follow the vendored Alibaba Java Development Manual skills under
`.agents/skills/common/java-*` for Java code, tests, persistence, logging,
security, and project structure. Use
`.agents/skills/common/checking-java-syntax-style/SKILL.md` as the project
router for running automated checks and selecting the relevant manual section.
