# Task

Improve the practical responsibilities of project role agents, starting with
the MR agent.

## User Request

The MR agent must review more than branch flow. It should check code
maintainability and readability, reuse mature agent/review practices, and apply
different responsibilities for different MR types.

## Acceptance Criteria

- MR agent distinguishes development, bugfix, release, and protected MRs.
- Development MRs focus on feature code quality, readability, maintainability,
  tests, and correctness.
- Feature-to-release MRs focus on the feature's impact on the whole release.
- InventoryFlow-specific review lenses are included.
- Verification and self-learning evidence are recorded.

## Non-Goals

- No business Java code changes.
- No runtime multi-agent orchestrator.
