# Self-Learning Review

## Task

Explore and implement the first API security boundary.

## Evidence

The capability catalog had authorization as a candidate, while all business
endpoints were unauthenticated. Official Spring Security guidance supported a
filter-chain and PasswordEncoder-based bounded baseline.

## What Worked

The goal tree separated security from reconciliation research and kept the
implementation independently verifiable through 401/403 tests.

## Friction

The first full test run exposed a WebMvcTest slice using Boot fallback security,
and the database gate exposed non-idempotent cleanup when its container was
absent. Both were corrected and re-run.

## Capability Gap

Existing tests did not make authentication assumptions explicit, and the
database test helper treated cleanup as a guaranteed existing resource.

## Capability To Solidify

Security tests must assert public/protected boundaries, and owned test resources
must be cleaned idempotently.

## Generality

Applies to future protected APIs, test slices, and project-owned verification
containers.

## Proposed Persistence

Keep the security reference, request tests, and cleanup fix. No new skill is
needed; existing Java/security and verification skills remain sufficient.

## Replay Check

Future business endpoints must be added to explicit role rules and covered by
401/403 tests; missing test containers can be safely removed.

## Safety Check

No credentials were committed; production credentials remain required through
environment variables, and browser-embedded credentials are documented as a
non-production boundary.

## Decision

`refine` security verification and `keep` the existing verification capability.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| Java security standards | `.agents/skills/common/checking-java-syntax-style` and local reference | refine | Add role-boundary test evidence through the requirement. |
| Production database verification | `harness/testing/start-inventoryflow-postgres.ps1` | refine | Cleanup is idempotent when the owned container is absent. |
| Security capability catalog entry | `docs/stable/project-capability-catalog.md` | keep | Moved from candidate to in-progress for TurInv-045. |
