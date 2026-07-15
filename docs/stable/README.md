# Stable Layer

This layer stores long-lived project truth. It should be small, stable, and
authoritative.

## Contents

- `project-direction.md`: durable business direction, reliability goals, and
  scope boundary.
- `system-architecture.md`: high-level architecture and system diagram.
- `module-boundaries.md`: module ownership, dependencies, and forbidden edges.
- `data-flow.md`: core data movement, state changes, and persistence flow.

Legacy domain documents under `docs/domain/` are stable-layer sources until
they are migrated.
