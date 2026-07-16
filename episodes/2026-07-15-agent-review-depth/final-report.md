# Final Report

## Task

Improved MR agent review depth and branch-type-specific responsibilities.

## Context Used

Used harness routing, branch policy, existing MR agent, and mature PR/code
review practices.

## Files Changed

- `docs/harness/mr-review-policy.md`
- `.agents/agents/mr-agent.md`
- `.agents/agents/README.md`
- `docs/harness/agent-roles.md`
- `AGENTS.md`
- `docs/harness/context-map.md`

## Verification

Passed syntax, security, functional, and Codex prompt-input checks. Functional
checks skipped app compile/tests because the Java app project is not present yet.

## Failure Attribution

None so far.

## Remaining Risks

The policy is executable guidance for Codex agents, not an automated PR bot.
