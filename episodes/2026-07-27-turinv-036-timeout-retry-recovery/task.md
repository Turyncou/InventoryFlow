# Task

- Task: TurInv-036 timeout, retry, degradation, health, and recovery contracts.
- Goal: provide a bounded synchronous resilience foundation for future external
  payment, inventory, and callback integrations.
- Branch flow: work -> feature/TurInv-036-timeout-retry-recovery-contracts ->
  release/0.1.0.
- Non-goals: database replay, distributed state, deployment topology, and
  automatic retries for non-idempotent business commands.
