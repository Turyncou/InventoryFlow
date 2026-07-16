# Plan

1. Align TurInv-017 feature/work branches to the latest release baseline.
2. Add payment confirmation tests including repeated and concurrent callbacks.
3. Add payment idempotency persistence and service transaction.
4. Deduct frozen inventory and write `DEDUCT` ledger records once.
5. Record the concurrency and test-transaction learning.
