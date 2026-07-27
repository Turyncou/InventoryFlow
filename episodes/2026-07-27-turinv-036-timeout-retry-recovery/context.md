# Context

- Business invariants remain authoritative in `docs/domain/invariants.md`.
- The design is recorded in
  `docs/design/TurInv-036-timeout-retry-recovery-contracts.md`.
- The implementation is isolated in `app/.../resilience/` and is not wired
  into current inventory, order, payment, or ledger transactions.
- The project direction requires high availability, but this slice is a
  reusable contract, not a production deployment claim.
