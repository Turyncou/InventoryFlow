# Self-Learning

## User Signal

The user clarified that local pressure tests must prove successful execution without driving a notebook to its limit.

## Failure Attribution

This was a test-design boundary, not an application defect. The harness surface was the load profile and its documentation.

## Capability Audit

| Capability | Decision | Reason |
| --- | --- | --- |
| High-concurrency testing standard | refine | Make conservative local baselines and evidence boundaries explicit. |
| Server API load/stress baseline | keep | One owner now provides repeatable k6 profiles and verification. |
| Production database verification | keep | Separate concern with independent PostgreSQL evidence. |
| PowerShell argument safety | keep | Reusable for the runner and future project commands. |

The durable change is recorded in `docs/standards/high-concurrency-testing.md`, the capability pool, and the TurInv-032 design.
