# InventoryFlow Agent Map

This file is a navigation map for agents. It should stay short.

Do not treat `AGENTS.md` as the full project rulebook. If you need details, follow the map below and read the referenced files before acting.

## Project Identity

InventoryFlow is a Java full-stack inventory and order consistency system for
realistic business scenarios. It manages product inventory, order creation,
payment confirmation, order cancellation, and inventory ledger tracking.

The product focus is preventing inventory oversell, duplicate deduction,
inconsistent order states, and repeated payment callback effects while keeping
every inventory freeze, deduction, and release traceable.

The harness is not a generic platform detached from the project. It is the operating structure around InventoryFlow: it defines how agents read context, plan work, generate code, verify behavior, attribute failures, and record evidence.

## Repository Areas

```text
InventoryFlow/
  AGENTS.md                    # Agent navigation map
  app/                         # Java Spring Boot application
  frontend/                    # React + TypeScript + Vite browser application
  docs/
    README.md                  # Documentation layer policy
    guide/                     # Local README companion and visual project guide
    stable/                    # Stable architecture, module boundaries, data flow
    standards/                 # Coding, testing, CI, review, harness rules
    design/                    # Feature designs, progress, acceptance, release status
    plans/                     # Current iteration, backlog, analyzed requirements
    domain/                    # Legacy stable-layer compatibility entry points
    engineering/               # Legacy standards-layer compatibility entry points
    harness/                   # Legacy harness standards and routing entry points
  .agents/agents/              # Role agents for requirements, implementation, testing, acceptance, MR
  .agents/skills/              # Common and InventoryFlow-specific project skills
  episodes/                    # Persisted records for decision-grade agent runs
  harness/                     # Optional executable harness scripts/prompts/configuration
    startup/                   # Startup context collection and Codex launch helpers
```

## Where To Look

| Need | Read |
| --- | --- |
| Understand the project business direction | `docs/stable/project-direction.md` |
| Get the project overview quickly | `README.md`, `docs/guide/index.html` |
| Know the goal used by roadmap exploration | `docs/stable/project-direction.md`, `.agents/skills/common/explore-and-start-development/SKILL.md` |
| Navigate implemented capabilities and all requirement statuses | `docs/stable/project-capability-catalog.md` |
| Read local external-method summaries | `docs/standards/local-reference-materials.md`, `docs/references/` |
| Verify production database locking | `docs/references/testcontainers-production-db-reference.md`, `docs/design/TurInv-031-production-db-lock-isolation-verification.md` |
| Run server load and stress baselines | `docs/design/TurInv-032-server-api-load-stress-testing.md`, `harness/testing/run-server-load-test.ps1` |
| Understand the harness concept for this repo | `docs/harness/overview.md` |
| Understand documentation layers | `docs/README.md` |
| Check stable architecture and boundaries | `docs/stable/project-direction.md`, `docs/stable/system-architecture.md`, `docs/stable/module-boundaries.md`, `docs/stable/data-flow.md` |
| Resume development progress | `docs/plans/development-progress.md`, then `docs/stable/project-capability-catalog.md`, then `docs/plans/current-iteration.md` |
| Check current iteration or backlog | `docs/plans/current-iteration.md`, `docs/plans/backlog.md` |
| Understand role-agent workflow | `docs/harness/agent-roles.md`, `.agents/agents/README.md` |
| Implement frontend behavior | `.agents/agents/frontend-development-agent.md`, `.agents/agents/ui-acceptance-agent.md`, `docs/engineering/verification.md` |
| Route frontend design, polish, performance, and accessibility skills | `docs/harness/frontend-skill-routing.md`, `docs/standards/frontend-web-guidelines.md` |
| Apply Superpower skills in workflow | `docs/harness/superpower-skill-integration.md` |
| Apply cross-cutting coding-agent guardrails | `.agents/skills/karpathy-guidelines/SKILL.md` |
| Run feature-completion self-learning | `docs/harness/self-learning.md`, `.agents/agents/harness-learning-agent.md` |
| Audit the durable harness capability pool | `docs/harness/capability-pool.md`, `docs/harness/self-learning.md` |
| Decide which context files to read for a task | `docs/harness/context-map.md` |
| Create/update an episode record | `docs/harness/episode-format.md` |
| Understand the business domain | `docs/domain/domain-rules.md` |
| Check business invariants | `docs/domain/invariants.md` |
| Check order states and allowed transitions | `docs/domain/state-machine.md` |
| Understand Java app technology choices | `docs/engineering/technical-guidelines.md` |
| Know what tests or commands prove correctness | `docs/engineering/verification.md` |
| Debug failed work | `docs/engineering/failure-attribution.md` |
| Use RAG/MCP context | `docs/harness/rag-mcp-usage.md` |
| Look up project memory when a current task needs prior decisions or evidence | `harness/memory/README.md` |
| Check autonomous Git policy | `.codex/config.toml`, `.codex/rules/default.rules` |
| Check branch and MR workflow | `docs/harness/git-branching-policy.md` |
| Check MR review responsibilities | `docs/harness/mr-review-policy.md`, `.agents/agents/mr-agent.md` |
| Grow or revise the harness | `docs/harness/harness-evolution.md`, `.agents/skills/common/evolving-harness/SKILL.md` |
| Check learning signals or user model | `docs/harness/learning-signals.md`, `docs/harness/user-model.md` |
| Check hook-based workflow gates | `docs/harness/hooks.md`, `.codex/hooks.json`, `harness/hooks/inventoryflow-checks.ps1` |
| Check production deployment blockers | `docs/standards/production-readiness-checklist.md`, `README.md` |
| Maintain release-facing project documentation | `docs/harness/release-documentation.md`, `README.md`, `docs/guide/index.html`, `docs/plans/development-progress.md`, `docs/stable/project-capability-catalog.md` |
| Refresh startup environment and tool context | `docs/harness/startup-context.md`, `docs/standards/project-tool-inventory.md`, `.codex/hooks.json`, `harness/hooks/codex-session-start-hook.ps1` |
| Use project conversation commands | `docs/harness/user-commands.md` |
| Start a requirement development flow | `.agents/skills/common/start-requirement-development/SKILL.md`, `docs/harness/requirement-development-command.md`, `harness/startup/start-requirement-development.ps1` |
| Diagnose and fix a bug | `.agents/agents/bugfix-agent.md`, `docs/engineering/failure-attribution.md` |
| Choose a role agent for a workflow stage | `.agents/agents/README.md` |
| Find reusable or project-bound skills | `.agents/skills/README.md` |

## Task Routing

| Task Type | First Documents To Read |
| --- | --- |
| Requirements or product behavior | `docs/stable/project-direction.md`, `docs/domain/domain-rules.md`, `docs/domain/invariants.md`, `docs/harness/context-map.md` |
| Java implementation | `docs/stable/project-direction.md`, `docs/domain/invariants.md`, `docs/domain/state-machine.md`, `docs/engineering/technical-guidelines.md`, `docs/engineering/verification.md` |
| Frontend implementation | `.agents/agents/frontend-development-agent.md`, `.agents/agents/ui-acceptance-agent.md`, `docs/stable/project-direction.md`, `docs/domain/domain-rules.md`, `docs/engineering/verification.md` |
| Test failure or wrong behavior | `docs/engineering/failure-attribution.md`, `docs/domain/invariants.md`, `docs/engineering/verification.md` |
| Harness workflow or prompt changes | `docs/harness/overview.md`, `docs/harness/context-map.md`, `docs/harness/episode-format.md` |
| Startup context or project tool inventory changes | `docs/harness/startup-context.md`, `docs/standards/project-tool-inventory.md`, `docs/harness/context-map.md` |
| Requirement development command changes | `docs/harness/requirement-development-command.md`, `docs/harness/git-branching-policy.md`, `docs/harness/context-map.md` |
| RAG/MCP retrieval decisions | `docs/harness/rag-mcp-usage.md`, then the relevant domain or engineering document |
| Documentation structure changes | `docs/README.md`, `docs/harness/context-map.md`, `docs/harness/harness-evolution.md` |
| Release documentation synchronization | `docs/harness/release-documentation.md`, `README.md`, `docs/guide/index.html`, `docs/plans/development-progress.md`, `docs/stable/project-capability-catalog.md` |

## Authority Order

When sources conflict, use this order:

1. `AGENTS.md`
2. `docs/harness/context-map.md`
3. `docs/stable/project-direction.md`
4. `docs/domain/invariants.md`
5. `docs/domain/domain-rules.md`
6. `docs/domain/state-machine.md`
7. `docs/engineering/technical-guidelines.md`
8. Existing code and tests under `app/`
9. Episode notes under `episodes/`

If the conflict affects behavior, stop and make the conflict explicit before editing.

## Working Rule

At the start of every new session, read `docs/plans/development-progress.md`
after this file.

On the first user turn after a project startup or resume, complete the
InventoryFlow startup scan installed by the `SessionStart` hook before handling
the user's request.

If the user sends a message that starts with a project command in
`docs/harness/user-commands.md`, execute that command flow. Do not define,
override, or reinterpret official Codex slash commands such as `/status`.

Before changing code or harness behavior, read the documents routed above.
Persist an episode only when the threshold in `docs/harness/episode-format.md`
is met.
