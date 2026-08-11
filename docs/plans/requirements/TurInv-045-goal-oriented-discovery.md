# TurInv-045 Goal-Oriented Discovery

## Goal Tree

- Goal: credible high-concurrency, high-availability inventory consistency
  system.
  - Outcome: operators and integrations can identify callers and restrict
    mutation access.
    - Capability: API authentication and role authorization baseline.
  - Outcome: inventory state can be corrected from evidence.
    - Capability: reconciliation and repair workflow; `needs-research` because
      correction authority, replay semantics, and operational controls are not
      yet defined.

## Impact Map

| Actor | Impact | Deliverable |
| --- | --- | --- |
| API operator/integration | authenticate requests and limit mutations | Spring Security request rules and environment-backed credentials |
| Incident responder | distinguish read access from mutation authority | operator/read-only roles and 401/403 behavior |
| Operations owner | avoid embedding secrets in source | documented deployment variables and TLS boundary |

## Candidate Decisions

| Candidate | Engineering value | Cost/risk | Decision |
| --- | --- | --- | --- |
| API authentication and role authorization | protects current business APIs and establishes a reusable security boundary | requires frontend credential strategy and later identity integration | adopt |
| Inventory/ledger reconciliation and repair | supports recovery and audit correctness | repair authority, idempotency, conflict handling, and evidence model need research | needs-research |
| Full OAuth/OIDC identity platform | production-grade federation | external provider and user lifecycle are not present in the project | defer |

## Adopted Requirement

Implement a bounded API security baseline:

- `/api/health` remains public for load balancer probes.
- Business reads require `ROLE_READONLY` or `ROLE_OPERATOR`.
- Business mutations require `ROLE_OPERATOR`.
- Credentials are supplied through environment-backed configuration and encoded
  with `PasswordEncoder`; no secrets are committed.
- Unauthenticated requests receive 401 and authenticated users without the
  required role receive 403.

## Acceptance Criteria

- Given no credentials, when a protected API is requested, then the response is
  401 and no business operation runs.
- Given a read-only user, when a read endpoint is requested, then it succeeds;
  when a mutation endpoint is requested, then it returns 403.
- Given an operator, when a business read or mutation is requested, then the
  existing invariant and validation behavior remains unchanged.
- Given a health probe, when `/api/health` is requested without credentials,
  then it returns the existing healthy response.
- Given production configuration, when credentials are absent, then startup
  fails rather than silently using a committed or weak production credential.

## Verification and Traceability

- Unit/integration: Spring Security request authorization tests.
- Regression: existing Java suite and PostgreSQL concurrency test.
- HTTP: authenticated and unauthenticated smoke requests.
- Release evidence: README, production checklist, and this requirement.

## Non-Goals

OAuth/OIDC, user registration, password reset, session UI, fine-grained object
ACLs, audit event persistence, and frontend login UX are separate requirements.
