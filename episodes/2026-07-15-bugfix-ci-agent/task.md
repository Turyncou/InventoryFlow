# Task

Add a dedicated bugfix agent and extend Java syntax/style checking with CI
constraint checks.

## User Request

Create a bugfix agent responsible for diagnosing and resolving error messages.
Extend the previously created Java standard-checking agent so it also checks CI
constraints. Research mature network practices before building.

## Acceptance Criteria

- A self-contained bugfix agent exists.
- Bugfix agent covers error triage, reproduction, hypothesis testing, root
  cause, minimal fix, regression proof, and verification.
- Java syntax/style skill includes CI constraint responsibilities.
- CI workflow checks are executable through project hooks.
- Routing docs reference the bugfix and CI check paths.

## Non-Goals

- No Java business code implementation.
- No dependency on a hosted CI provider API.
