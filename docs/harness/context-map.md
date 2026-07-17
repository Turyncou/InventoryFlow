# Harness Context Map

Use this file to decide which project documents to read before acting.

## Default Context

For any task that may change product behavior, harness workflow, verification rules, or project policy, start with:

1. `AGENTS.md`
2. `docs/plans/development-progress.md`
3. `docs/stable/project-capability-catalog.md`
4. This file
5. `docs/README.md` when creating or moving documentation
6. The task-specific documents below

## Documentation Layer Context

Use when creating, moving, or reorganizing documentation.

Read:

- `docs/README.md`
- `docs/stable/README.md`
- `docs/standards/README.md`
- `docs/design/README.md`
- `docs/plans/README.md`

Expected output:

- New documents stored in the correct layer.
- Compatibility notes when legacy paths remain.
- Navigation updates in `AGENTS.md` or this context map when entry points change.

## Project Direction Context

Use when changing the product background, durable business purpose, reliability
goals, or product scope boundary.

Read:

- `docs/stable/project-direction.md`
- `docs/domain/domain-rules.md`
- `docs/domain/invariants.md`
- `docs/stable/system-architecture.md`

Expected output:

- Stable direction remains the source of truth.
- Legacy domain and harness entry points link back to the stable direction.
- No implementation behavior changes unless explicitly requested.

## Requirements Context

Use when changing product behavior, API behavior, or acceptance criteria.

Read:

- `docs/stable/project-direction.md`
- `docs/domain/domain-rules.md`
- `docs/domain/invariants.md`
- `docs/domain/state-machine.md`
- `docs/harness/episode-format.md`

Expected output:

- Updated requirement or domain document.
- Updated acceptance criteria.
- Episode record only if the persistence threshold in `docs/harness/episode-format.md` is met.

## Goal-Oriented Requirements Exploration

Use when the user asks what the project should build next, whether the target
is complete, or which capabilities and extreme cases are still missing. The
exploration skill reads the durable goal from `docs/stable/project-direction.md`
and takes no goal argument.

Read:

- `.agents/agents/goal-oriented-requirements-exploration-agent.md`
- `docs/stable/project-capability-catalog.md`
- `docs/stable/project-direction.md`
- `docs/stable/system-architecture.md`
- `docs/plans/development-progress.md`
- `docs/plans/requirements/`
- authoritative external market and requirements-engineering sources

Expected output:

- goal tree and impact map;
- current capability inventory and evidence-backed gaps;
- market/scenario value assessment and project engineering value assessment;
- explicit `adopt`, `defer`, `reject`, or `needs-research` decisions;
- extreme cases, dependencies, and traceability links;
- an adopted requirement that can enter the normal
  `$start-requirement-development` flow.

Do not calculate InventoryFlow revenue or commercial ROI: this is an
experimental engineering-validation project.

## Java Implementation Context

Use when adding or changing Java application code.

Read:

- `docs/stable/project-direction.md`
- `docs/domain/invariants.md`
- `docs/domain/domain-rules.md`
- `docs/domain/state-machine.md`
- `docs/engineering/technical-guidelines.md`
- `docs/engineering/verification.md`
- `docs/standards/high-concurrency-testing.md` when the change touches
  inventory, order state, payment, ledger, locking, transaction behavior, or
  release readiness.
- Related code and tests under `app/`

Expected output:

- Tests for the changed behavior.
- Minimal implementation.
- Verification result.
- Episode record only if the persistence threshold in `docs/harness/episode-format.md` is met.

## Frontend Implementation Context

Use when adding or changing browser UI, frontend routes, components, state,
API clients, styles, visual behavior, or accessibility behavior.

Read:

- `docs/stable/project-direction.md`
- `docs/domain/domain-rules.md`
- `docs/engineering/verification.md`
- `.agents/agents/frontend-development-agent.md`
- `.agents/agents/ui-acceptance-agent.md`
- `docs/harness/git-branching-policy.md`
- Existing frontend package, tests, routes, components, and design conventions
  once a frontend directory exists.

Expected output:

- `TurFro-###` task number for frontend features.
- Frontend implementation using `frontend-design`.
- Browser, accessibility, and responsive verification evidence.
- UI acceptance result before MR.
- Episode record only if the persistence threshold in `docs/harness/episode-format.md` is met.

## Debugging Context

Use when tests fail, behavior is wrong, or an invariant appears violated.

Read:

- `.agents/agents/bugfix-agent.md`
- `docs/engineering/failure-attribution.md`
- `docs/domain/invariants.md`
- `docs/domain/state-machine.md`
- `docs/engineering/verification.md`
- Failing output and related code.

Expected output:

- Root cause.
- Regression test or preserved failing test.
- Fix.
- Verification result.
- Failure attribution in the episode final report.

## Harness Context

Use when changing prompts, scripts, context routing, verification workflow, or episode structure.

Read:

- `docs/harness/overview.md`
- `docs/harness/context-map.md`
- `docs/harness/harness-evolution.md`
- `docs/harness/episode-format.md`
- `docs/harness/rag-mcp-usage.md`
- `docs/harness/hooks.md` when changing hook-based checks or autonomous Git gates.
- `docs/harness/user-commands.md` when changing project conversation commands.
- `docs/standards/local-reference-materials.md` when external research is
  being localized for agents or skills.
- `docs/harness/startup-context.md` and
  `docs/standards/project-tool-inventory.md` when changing startup context
  collection or persistent tool knowledge.

Expected output:

- Updated harness document or script.
- No Java business code changes unless explicitly required.

## PowerShell Command Execution

Use when a task requires PowerShell commands, especially Git commits, paths,
JSON, nested shells, or commands with Chinese text and quotation marks.

Read:

- `.agents/skills/common/using-powershell-safely/SKILL.md`
- `docs/harness/hooks.md` when the command changes a hook or gate
- `docs/harness/git-branching-policy.md` when the command changes Git state

Expected output:

- Argument boundaries are explicit and not assembled through unsafe string
  evaluation.
- Commit messages are checked literally before mutation.
- The command exit code and resulting repository state are verified.

## Startup Context

Use when changing automatic startup context collection, local environment
snapshots, or persistent project tool inventory.

Read:

- `docs/harness/startup-context.md`
- `docs/plans/development-progress.md`
- `docs/harness/requirement-development-command.md` when changing requirement
  start commands.
- `docs/standards/project-tool-inventory.md`
- `.codex/hooks.json`
- `harness/hooks/codex-session-start-hook.ps1`
- `harness/startup/collect-startup-context.ps1`
- `harness/startup/start-codex-with-context.ps1`
- `harness/startup/start-requirement-development.ps1` when changing requirement
  start commands.

Expected output:

- Startup and resume guidance points to `docs/plans/development-progress.md`.
- Startup and resume also read `docs/stable/project-capability-catalog.md` as
  the global function and requirement navigation.
- Startup context scanning is repository-scoped and model-driven on the first
  user turn after the project `SessionStart` hook installs the scan instruction.
- Startup snapshot remains machine-local under `.codex/cache/`.
- Durable project tool knowledge is updated in
  `docs/standards/project-tool-inventory.md`.
- Collector changes avoid scanning heavy generated directories.

Maintaining startup context should reduce repeated discovery work without
turning volatile local data into committed project truth.

## Requirement Development Start

Use when starting a new requirement implementation from the command line.

Read:

- `docs/plans/development-progress.md`
- `docs/harness/requirement-development-command.md`
- `docs/harness/git-branching-policy.md`
- `docs/plans/requirements/` for existing requirement starts
- The generated requirement start file after the command runs

Expected output:

- Development progress is updated when starting or materially changing work.
- Feature branch represents the requirement's functional scope.
- Work branch is short-lived and belongs to the feature branch.
- Requirement plan exists under `docs/plans/requirements/`.
- Startup context has been refreshed before planning or implementation.

## User Conversation Commands

Use when the user sends a project conversation command in the conversation box.
Project commands use the `@` prefix and must not override official Codex slash
commands.

Read:

- `docs/harness/user-commands.md`
- `docs/plans/development-progress.md`
- `docs/harness/requirement-development-command.md` for
  `@start-requirement`
- `.agents/skills/common/explore-and-start-development/SKILL.md`
- `.agents/skills/common/continue-project-work/SKILL.md`

Expected output:

- Command behavior follows the registered command document.
- Mutating commands still follow branch, verification, and approval policy.

## Agent Role Context

Use when assigning or designing a role-specific agent for Java full-stack work.

Read:

- `.agents/agents/README.md`
- The selected role file under `.agents/agents/`
- `.agents/skills/README.md`
- `docs/harness/superpower-skill-integration.md`
- The task-specific domain, engineering, or harness documents listed above

Expected output:

- Selected role agent.
- Required Superpower skill for the workflow stage.
- Required inputs and handoff target.
- Verification or acceptance evidence appropriate to that role.

## Superpower Skill Context

Use when planning or executing a feature, bugfix, review, verification, or
multi-step development workflow.

Read:

- `docs/harness/superpower-skill-integration.md`
- The relevant role agent under `.agents/agents/`
- The selected Superpower skill body before applying it

Expected output:

- Superpower skills are applied as stage-level engineering discipline.
- InventoryFlow document layers, branch rules, self-learning, and MR gates
  remain authoritative.

## MR Review Context

Use when preparing or reviewing a merge request.

Read:

- `docs/harness/git-branching-policy.md`
- `docs/harness/mr-review-policy.md`
- `.agents/agents/mr-agent.md`
- `docs/engineering/verification.md`
- `docs/engineering/technical-guidelines.md`
- Domain documents when business behavior changes

Expected output:

- MR type and target/source branches.
- Findings ordered by severity.
- Development-code maintainability assessment or release-impact assessment.
- Verification evidence and merge recommendation.

## Self-Learning Context

Use after every feature implementation and whenever a learning trigger appears.

Read:

- `docs/harness/self-learning.md`
- `docs/harness/capability-pool.md`
- `docs/harness/learning-signals.md`
- `docs/harness/user-model.md`
- `.agents/agents/harness-learning-agent.md`
- `docs/harness/harness-evolution.md`
- The relevant episode and verification evidence

Expected output:

- Self-learning review.
- Decision: `solidify`, `signal`, `episode-only`, or `none`.
- Updated learning signal, user model, docs, skill, role agent, or hook only when justified.

The self-learning review must audit the capability pool after every completed
feature and choose `keep`, `merge`, `refine`, `retire`, or `signal` for affected
capabilities.
