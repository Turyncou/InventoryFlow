# InventoryFlow Agent Roles

InventoryFlow uses lightweight role agents instead of adopting a full external
multi-agent framework at this stage.

Each agent file defines:

- responsibility boundary;
- required context;
- mature external patterns or tools to reuse;
- required outputs;
- handoff contract to the next agent.

Each role agent must be self-contained. Do not rely on a shared checklist to
understand an agent's job; migrate reusable methods into the specific agent
that owns the work.

## Agents

| Agent | Purpose |
| --- | --- |
| `goal-oriented-requirements-exploration-agent.md` | Research project goals, market problems, capability gaps, and positive-value requirements before normal requirement analysis. |
| `requirements-analysis-agent.md` | Convert user intent into requirements and acceptance criteria. |
| `implementation-agent.md` | Implement Java full-stack changes under project and Alibaba Java standards. |
| `frontend-development-agent.md` | Implement frontend features with `frontend-design`, browser tests, API integration, and UI acceptance evidence. |
| `bugfix-agent.md` | Reproduce, diagnose, fix, and verify defects from error evidence. |
| `testing-agent.md` | Design and run backend, frontend, integration, and regression tests. |
| `functional-acceptance-agent.md` | Accept or reject behavior against requirements and domain rules. |
| `ui-acceptance-agent.md` | Validate UI behavior, accessibility, visual stability, and interaction quality. |
| `harness-learning-agent.md` | Run mandatory feature-completion self-learning reviews and classify learning signals. |
| `skill-curation-agent.md` | Create or improve skills from validated reusable capability gaps. |
| `mr-agent.md` | Prepare and review MRs with branch-specific responsibilities and quality gates. |

## Orchestration

Default flow:

```text
goal-oriented exploration (when scope is unclear or roadmap-level) -> requirements -> implementation/frontend development -> testing -> functional acceptance -> UI acceptance -> self-learning -> MR
bug report -> bugfix -> testing -> functional acceptance -> self-learning -> MR
```

Use only the agents relevant to the task. Keep decision records in episodes when
the persistence threshold in `docs/harness/episode-format.md` is met.

Apply Superpower skills according to
`docs/harness/superpower-skill-integration.md`. Project role agents remain the
owner of each stage; Superpower skills provide stage-specific engineering
discipline such as brainstorming, planning, TDD, verification, and review.
