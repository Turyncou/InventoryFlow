# Self-Learning Review

## Task

Implement product and inventory foundation for InventoryFlow.

## Evidence

TDD exposed the missing JPA dependencies, service classes, and API exception
mapping. Harness verification exposed Java checker false positives for
constructors and records, and the parent hook initially did not propagate child
checker failures.

## What Worked

The feature split kept TurInv-015 focused on product and inventory state, which
avoids coupling order, payment, and cancellation before the base model is stable.

## Friction

The Java style checker confused constructors and records with method names.
The parent hook reported syntax checks as passed even when the child Java agent
exited non-zero.

## Capability Gap

The harness needed more reliable Java syntax/style gate propagation.

## Capability To Solidify

Teach the Java checker to recognize constructors and records, and make the
parent hook fail when child checkers fail.

## Generality

This applies to every Java feature in InventoryFlow.

## Proposed Persistence

Persisted in `harness/hooks/java-syntax-style-agent.ps1` and
`harness/hooks/inventoryflow-checks.ps1`.

## Replay Check

The same constructor and record code now passes syntax checks cleanly, while
future child checker failures will fail the parent hook.

## Safety Check

The change tightens verification and does not weaken branch, sandbox, or review
policy.

## Decision

`solidify`
