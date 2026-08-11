# TurInv-045 API Authentication and Authorization

## Design

Use Spring Security's servlet filter chain with HTTP Basic as a bounded API
baseline. Define one public health endpoint and role-based request rules for
the existing product, order, payment, and cancellation APIs. Keep credentials
outside Git and use a password encoder for configured users.

## Roles

- `ROLE_READONLY`: health and business read endpoints.
- `ROLE_OPERATOR`: health, reads, and business mutations.

## Production Boundary

HTTP Basic is only acceptable behind TLS and with deployment-managed secrets.
The feature does not claim to provide identity federation, user lifecycle, or
production-ready browser login.

## Acceptance Evidence

The implementation must prove 401/403 behavior, role separation, public health,
unchanged business invariants, and fail-closed production configuration.
