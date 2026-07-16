# Plan

1. Align TurInv-016 feature/work branches to the latest release baseline.
2. Add order creation tests for success, insufficient inventory, API behavior,
   ledger evidence, and concurrent reservation.
3. Implement order, ledger, pessimistic inventory locking, and API layer.
4. Verify with targeted and full Maven tests.
5. Persist the learning that H2 did not prove conditional JPQL updates safe for
   this concurrency path.
