# Self-Learning Review

## Task

Persist repeated PowerShell quoting failures and the user's correction.

## Evidence

The TurFro-002 commit invocation failed with nested quote escaping, then
succeeded with PowerShell literal single-quoted arguments and separate `-m`
values.

## What Worked

Repository commit hooks correctly rejected malformed execution before creating
a bad commit.

## Friction

The agent composed PowerShell, Git, and JSON escaping in one tool command and
did not apply a preflight argument-boundary check.

## Capability Gap

No reusable project guidance explained how to preserve literal Git arguments or
how to verify the resulting state after a nested command.

## Capability To Solidify

Use explicit PowerShell argument boundaries, literal paths, separate commands,
and post-command state verification.

## Generality

Applies to all project PowerShell, Git, hook, and file operations.

## Proposed Persistence

Solidify in `using-powershell-safely`, route through the context map, and record
the preference and accepted learning signal.

## Replay Check

The skill's commit example uses the exact previously successful pattern:
single-quoted PowerShell arguments containing the required double quotes, with
each body line passed as a separate `-m` argument.

## Safety Check

The skill explicitly preserves hooks, approval, sandbox, branch, and system-file
protections and forbids `Invoke-Expression` for untrusted text.

## Decision

`solidify`.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| PowerShell argument safety | `.agents/skills/common/using-powershell-safely` | keep | Repeated quoting failure has a clear reusable owner. |
| Self-learning workflow | `docs/harness/self-learning.md`, `.agents/agents/harness-learning-agent.md` | refine | Add mandatory capability-pool review after every feature. |
| Capability pool registry | `docs/harness/capability-pool.md` | refine | Add one-owner and merge/retire lifecycle rules. |
