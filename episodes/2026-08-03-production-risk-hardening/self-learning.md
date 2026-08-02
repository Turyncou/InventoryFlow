# Self-Learning Review

## Task

Production risk hardening for dependency reproducibility and deployment smoke safety.

## Evidence

`latest` declarations were present in the frontend manifest; the lock resolved
versions, but the manifest still allowed future drift. The smoke command mutated
the database without an explicit safety boundary.

## What Worked

Existing lockfile, bounded production simulations, and release documentation
provided enough evidence to make narrow repository-level fixes.

## Friction

Parallel frontend verification overlapped with `npm ci`, causing a transient
missing-React test failure. Re-running after installation completed passed.

## Capability Gap

The production smoke workflow lacked a default read-only mode and the readiness
boundary was spread across README text rather than one checklist.

## Capability To Solidify

Keep smoke health-only by default and require explicit opt-in for writes. Keep
deployment prerequisites in a maintained checklist.

## Generality

Applies to deployment verification and release review, not business logic.

## Proposed Persistence

The script guard and `docs/standards/production-readiness-checklist.md` are the
smallest durable surfaces. No new agent or skill is needed.

## Replay Check

Running the smoke command without switches now cannot create product, order, or
payment data; the explicit switch documents the isolated-environment requirement.

## Safety Check

No system files, `main`, or `master` were modified or pushed.

## Decision

`refine` existing deployment verification guidance; `keep` bounded test gates.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| Production smoke verification | `harness/deployment/run-production-smoke.ps1` | refine | Default is now read-only; business writes require opt-in. |
| Release readiness guidance | `docs/standards/production-readiness-checklist.md` | keep | Centralizes environment blockers and repository evidence. |
| Startup/progress routing | `AGENTS.md`, `docs/plans/development-progress.md` | refine | Stale merged-branch statuses corrected. |
