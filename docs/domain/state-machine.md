# Order State Machine

InventoryFlow MVP order states:

```text
CREATED
PAID
CANCELLED
```

## Allowed Transitions

```text
CREATED -> PAID
CREATED -> CANCELLED
```

## Disallowed Transitions

```text
PAID -> CANCELLED
CANCELLED -> PAID
PAID -> CREATED
CANCELLED -> CREATED
```

Illegal transitions must fail explicitly and must not change inventory.

## Testing Expectations

Tests should cover:

- Successful payment from `CREATED`.
- Successful cancellation from `CREATED`.
- Repeated payment callback idempotency.
- Payment after cancellation rejection.
- Cancellation after payment rejection.

