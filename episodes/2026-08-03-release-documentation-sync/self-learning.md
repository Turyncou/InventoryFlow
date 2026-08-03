# Self-Learning Review

## Task

Make release-facing project documentation both accurate and enforceable.

## Evidence

The repository already had a written synchronization rule, but no mechanical
check. README also lacked a concise current-release snapshot.

## What Worked

The existing document layers and release MR policy provide clear owners for the
README, guide, progress document, and capability catalog.

## Friction

Windows PowerShell 5 parsed a UTF-8 script with Chinese literals incorrectly.

## Capability Gap

Release documentation had a review expectation but no visible pre-push signal.

## Capability To Solidify

Use an ASCII-only hook for portable structural checks and retain semantic review
in the MR agent.

## Generality

Applies to every future release branch and any repository-facing release docs.

## Proposed Persistence

Keep the contract in `docs/harness/release-documentation.md` and enforcement in
`harness/hooks/release-documentation-check.ps1`.

## Replay Check

On a future `release/<version>` push, missing files or baseline markers fail the
hook before the push proceeds.

## Safety Check

The gate does not modify files or push protected branches.

## Decision

`refine` release policy and `keep` the existing human MR semantic review.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| Release documentation synchronization | `docs/harness/release-documentation.md` | refine | Contract is now explicit and routed. |
| Release push policy | `harness/hooks/release-documentation-check.ps1` | keep | Structural markers are checked before release push. |
| Project capability navigation | `docs/stable/project-capability-catalog.md` | keep | Release evidence remains linked and historical. |
