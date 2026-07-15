# Module Boundaries

Use these boundaries when designing or reviewing InventoryFlow code.

## Application Boundaries

- Controllers own HTTP/API input validation and response shaping.
- Services own business transactions, orchestration, and domain rule execution.
- Repositories own persistence access only.
- Domain logic must preserve inventory, order, payment, and ledger invariants.
- DTOs must not leak persistence internals unless explicitly designed.

## Harness Boundaries

- `AGENTS.md` is navigation, not the full rulebook.
- `.agents/agents/` stores role-specific operating contracts.
- `.agents/skills/` stores reusable procedures.
- `harness/hooks/` stores executable local checks.
- `episodes/` stores evidence and decisions, not primary rules.

## Dependency Rules

- Business code must not depend on harness files.
- Harness scripts may inspect project files but must not change product behavior
  except through reviewed code changes.
- Feature implementation must happen on `work/*`; feature bug fixes on
  `bugfix/*`; both merge back to the owning `feature/*`.
