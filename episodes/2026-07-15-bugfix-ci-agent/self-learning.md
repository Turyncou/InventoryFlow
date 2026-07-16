# Self-Learning Review

## Task

Added bugfix and CI constraint checking capabilities.

## Evidence

- User requested a dedicated bugfix agent and CI responsibilities for the Java
  standard-checking agent.
- Existing agents had testing and implementation roles but no agent owned
  diagnosis from error message to root-cause fix.
- Existing Java syntax/style skill did not check CI workflow constraints.

## Failure Attribution

The harness role map lacked a dedicated bugfix owner and the Java check skill
had too narrow a scope for project delivery gates.

## Capability Gap

No self-contained bugfix role and no executable CI workflow constraint gate.

## Capability To Solidify

Add a bugfix agent and integrate CI constraint checks into existing hook-based
verification.

## Generality

Applies to all future bug reports and CI workflow changes.

## Proposed Persistence

- `.agents/agents/bugfix-agent.md`
- `harness/hooks/ci-constraints-agent.ps1`
- `.agents/skills/common/checking-java-syntax-style/SKILL.md`
- routing docs

## Replay Check

For a future failing command, routing should select `bugfix-agent` first. For a
changed `.github/workflows/*.yml` file, pre-commit/syntax checks should invoke
the CI constraints agent.

## Safety Check

Does not weaken branch, sandbox, review, or verification policy. Adds a new
blocking check for risky CI workflow changes.

## Decision

solidify
