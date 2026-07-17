# Self-Learning

## Failure Attribution

The 400 response was caused by stale frontend demo identifiers: the H2 database
started empty while the UI submitted fixed SKU and order values. The defect was
in frontend/API integration state, not the backend business rules.

## Capability Audit

| Capability | Decision | Reason |
| --- | --- | --- |
| Frontend standards | keep | The existing frontend gate caught the stale test contract after the fix. |
| API smoke verification | refine | Browser integration must use a real proxy request, not only component rendering. |
| Inventory domain invariants | keep | Backend inventory behavior passed unchanged. |

The reusable rule is recorded in the frontend implementation and its test:
never treat static demo IDs as persisted backend state during API integration.
