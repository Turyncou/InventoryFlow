# Agent Depth Policy

Role agents must be practical operating contracts, not only job titles. Each
agent should state which mature practice it reuses, what it checks, what it
outputs, and when it must stop.

## Reused Practices

- SWE-agent/OpenHands: inspect the codebase, make scoped edits, run commands,
  use failures as feedback, and preserve evidence.
- Cucumber BDD: separate discovery, formulation, and automation so requirements
  become examples and tests instead of vague prose.
- Test pyramid and Google testing practice: prefer fast focused tests, add
  integration/E2E tests for cross-boundary risk, and cover representative input
  classes.
- OWASP WSTG: include security abuse cases and data exposure checks when
  behavior touches auth, external input, or persistence.
- Playwright, Storybook, and axe: validate UI flows, component interactions,
  accessibility, responsive behavior, and visual stability.
- GitHub/Google code review practice: prioritize correctness, design,
  maintainability, readability, tests, and explicit risk.

## Agent Contract

Every role agent should provide:

- required context;
- decision gates;
- checklist or rubric;
- output template;
- handoff target;
- blocker conditions.

When an agent cannot produce a required output, it must return `blocked` with
missing evidence instead of inventing certainty.

## Shared Severity

Use these severities for findings:

- `blocker`: cannot proceed without fixing or explicit user decision.
- `high`: likely correctness, data, security, or release risk.
- `medium`: maintainability, coverage, or workflow risk that should be handled.
- `low`: useful improvement that does not block.

## Evidence Rule

Prefer direct evidence: file paths, command names, exit codes, failing examples,
screenshots, acceptance criteria, or linked episode notes. Avoid generic claims.
