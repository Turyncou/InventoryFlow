# System Architecture

InventoryFlow is planned as a Java Spring Boot backend with a project-specific
Engineering Harness around it.

```text
User/API Client
  -> Controller layer
  -> Application/Service layer
  -> Domain rules: inventory, order, payment, ledger
  -> Repository layer
  -> Database

Engineering Harness
  -> AGENTS.md navigation
  -> role agents and skills
  -> hooks and verification scripts
  -> episodes and self-learning records
```

The application under `app/` is the product. The harness defines how agents
change, verify, review, and learn around that product.
