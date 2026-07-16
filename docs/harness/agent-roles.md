# Agent Roles

InventoryFlow uses role agents as lightweight operating contracts. They are
stored under `.agents/agents/` and are intentionally simpler than a full
multi-agent runtime.

Each role file is self-contained. Mature external methods are migrated into the
agent that uses them instead of being referenced only as examples or centralized
in a shared checklist.

## External Patterns Reused

- MetaGPT: role-based software company workflow and SOP separation.
- SWE-agent and OpenHands: issue-to-code, test, iterate, and PR review patterns.
- Cucumber BDD: discovery, formulation, automation-ready examples, and
  acceptance criteria.
- Google SRE troubleshooting: symptom triage, observation gathering,
  hypothesis testing, treatment, and verification for bugfix work.
- Debugger workflows: breakpoints, watch variables, and state inspection when
  command output is insufficient.
- Test pyramid and Google testing practice: risk-based test depth and input
  coverage.
- OWASP WSTG: security abuse cases for external input, auth, and persistence.
- LangGraph, AutoGen, and CrewAI: useful future orchestration options, not a
  default dependency for this repository yet.
- Playwright: browser E2E, screenshots, and accessibility-oriented assertions
  for UI acceptance.
- Storybook test runner: component interaction testing when a frontend component
  catalog exists.
- axe-core: accessibility checks for browser UI.
- Percy or Chromatic: optional future hosted visual regression services.
- InventoryFlow frontend development agent: a project-local browser-facing role
  that migrates practical frontend agent methods into a self-contained
  contract and uses the `frontend-design` skill for UI implementation.

## Default Flow

```text
requirements-analysis-agent
  -> implementation-agent or frontend-development-agent
  -> testing-agent
  -> functional-acceptance-agent
  -> ui-acceptance-agent
  -> harness-learning-agent
  -> mr-agent
```

Parallel role-agent work is allowed only when dependency analysis shows the
features are independent. Features that share inventory, order state, payment,
ledger, database schema, or API contracts must be developed serially from the
latest `release/*` baseline. Within one feature, role agents may work in
parallel on independent implementation, testing, documentation, and review
slices, then converge through the same owning `work/*` branch.

Apply `docs/harness/superpower-skill-integration.md` across this flow. Role
agents define responsibility boundaries; Superpower skills define how to
execute high-risk steps such as brainstorming, implementation planning, TDD,
verification, code review, and branch completion.

Bugfix flow:

```text
bug report or failing command
  -> bugfix-agent
  -> testing-agent
  -> functional-acceptance-agent
  -> ui-acceptance-agent when UI is affected
  -> harness-learning-agent
  -> mr-agent
```

Frontend features use `frontend-development-agent` and `TurFro-###` task
numbers. UI acceptance is mandatory for frontend feature work unless the change
is documentation-only or non-visual tooling.

Skip agents that do not apply. For example, a backend-only refactor may skip UI
acceptance after the functional acceptance agent records why.

Every feature implementation must pass through `harness-learning-agent` before
MR preparation. The learning review is mandatory even when the decision is not
to solidify any new capability.

The MR agent must classify the MR before review. Development MRs
(`work/* -> feature/*` and `bugfix/* -> feature/*`) focus on code quality,
readability, maintainability, tests, and feature correctness. Release MRs
(`feature/* -> release/*`) focus on the feature's impact on the release,
cross-feature risk, rollout, rollback, and remaining verification gaps.

## Why Not A Framework Yet

The current harness already has durable context files, skills, hooks, branch
policy, and episodes. Role files provide the missing coordination layer without
adding runtime complexity. Add LangGraph, AutoGen, CrewAI, or another
orchestrator only when the project needs automated cross-agent scheduling.
