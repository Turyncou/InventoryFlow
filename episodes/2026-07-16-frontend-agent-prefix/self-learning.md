# Self-Learning Review

## Task

Add frontend task-prefix and frontend development-agent capability.

## Evidence

The user clarified that InventoryFlow is full-stack, not backend-only, and that
frontend work needs its own task prefix, frontend-focused agent, and UI
acceptance gate.

## What Worked

Existing UI acceptance and role-agent structure provided a clear place to add
frontend development without introducing a full orchestration framework.

## Friction

Branch policy, commit hooks, and requirement-start scripts assumed every task
used `TurInv-###`.

## Capability Gap

The harness lacked a first-class frontend feature path and could not allocate
or validate frontend task numbers.

## Capability To Solidify

Frontend features must use `TurFro-###`, the frontend development agent,
`frontend-design`, browser verification, and UI acceptance evidence.

## Generality

Applies to all future browser UI, frontend API integration, accessibility,
visual design, and UI acceptance work.

## Proposed Persistence

Persist in `.agents/agents/frontend-development-agent.md`, branch policy,
hooks, verification guide, context map, requirement-start docs/script, and MR
policy.

## Replay Check

A future request such as "实现库存操作台页面" should now infer `TurFro`, create
`feature/TurFro-###-*` and `work/TurFro-###-*`, use `frontend-design`, and
require UI acceptance before MR.

## Safety Check

This expands task classification and verification. It does not weaken branch,
review, sandbox, or release-to-master protection.

## Decision

`solidify`: update agent, docs, scripts, and hooks now.
