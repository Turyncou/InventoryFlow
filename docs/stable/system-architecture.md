# System Architecture

InventoryFlow is planned as a Java Spring Boot backend with a project-specific
Engineering Harness around it.

The product is an inventory and order consistency system. Its architecture must
protect the lifecycle around inventory reservation, order creation, payment
confirmation, cancellation, and inventory ledger tracking.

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
change, verify, review, and learn around that product. See
`docs/stable/project-direction.md` for the durable business direction.
