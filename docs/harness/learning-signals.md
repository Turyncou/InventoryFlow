# Learning Signals

This file tracks unresolved signals that may become docs, skills, hooks, role
changes, or user-model entries after review.

Use concise entries. Do not treat this file as proof that a rule should change.

## Entry Template

```md
## YYYY-MM-DD short-name

- Signal:
- Evidence:
- Frequency:
- Impact:
- Suspected capability gap:
- Candidate persistence:
- Generality:
- Status: open | accepted | rejected | superseded
- Owner:
```

## Active Signals

## 2026-11-25 formal-memory-development-provenance

- Signal: TurInv-048 exercised memory using actual development outcomes and replayed event and role inputs.
- Evidence: The isolated run showed terminal gating, missing hidden suite enforcement, v1 promotion, and progressive retrieval. The formal store stayed at zero approved memories.
- Impact: A later live TurInv-047 development Turn proved terminal attribution and automatic same-model generation. Its real candidate was screened out because the allowlisted tool metadata did not establish a useful project fact. Official approval still lacks end-to-end evidence.
- Next verification: Use a consented development session, independent same-model role contexts and both formal suites. Check native event provenance and the approved record without exposing hidden material.
- Status: open
- Owner: TurInv-047 project memory workflow

## Accepted Signals

## 2026-07-27 maven-wrapper-comma-selector

- Signal: A comma-separated Maven `-Dtest` selector is reparsed by the
  project's PowerShell wrapper and fails before Maven starts.
- Evidence: The TurInv-036 focused selector failed at the wrapper boundary;
  direct cached Maven verification with Java 20 passed.
- Frequency: reproduced during TurInv-036 focused verification.
- Impact: can create false test failures and waste debugging turns.
- Suspected capability gap: PowerShell guidance lacked wrapper argument
  reparsing and the Java version required by cached dependencies.
- Candidate persistence: `.agents/skills/common/using-powershell-safely/SKILL.md`.
- Generality: applies to all comma-containing Maven selectors in InventoryFlow.
- Status: accepted
- Owner: harness-learning-agent

## 2026-07-17 powershell-argument-boundaries

- Signal: PowerShell quoting and nested Git commit arguments caused repeated
  malformed commit attempts.
- Evidence: The TurFro-002 commit command failed once on escaped subject
  quoting, then succeeded after switching to literal single-quoted arguments;
  the user explicitly requested this pattern be learned.
- Frequency: repeated in one feature flow and directly user-corrected.
- Impact: wasted turns and risked malformed commit messages or unintended
  command arguments.
- Suspected capability gap: no project skill for PowerShell argument-boundary
  design and post-command state verification.
- Candidate persistence: `.agents/skills/common/using-powershell-safely`,
  `docs/harness/context-map.md`, `docs/harness/user-model.md`.
- Generality: applies to all InventoryFlow shell, Git, hook, and file commands.
- Status: accepted
- Owner: harness-learning-agent

## 2026-07-15 official-command-boundary

- Signal: User clarified that `/status` is an official Codex command and must
  not be redefined by the project harness.
- Evidence: The assistant treated `/status` as the requested project command
  instead of recognizing it as an example of command style.
- Frequency: first explicit command-boundary correction, high workflow impact.
- Impact: project instructions could conflict with Codex native behavior and
  confuse users.
- Suspected capability gap: missing distinction between official Codex command
  names and project conversation commands.
- Candidate persistence: `docs/harness/user-commands.md`, `AGENTS.md`,
  `docs/harness/context-map.md`.
- Generality: applies to all future project command design.
- Status: accepted
- Owner: harness-learning-agent

## 2026-07-15 mr-timing-feature-readiness

- Signal: User clarified that a work branch should not automatically open or
  merge an MR at the end of a conversation.
- Evidence: The assistant previously treated conversation completion as a
  prompt to push and prepare merge flow even when feature readiness was the real
  gate.
- Frequency: first explicit MR timing correction, high process impact.
- Impact: incomplete feature work could be reviewed or merged prematurely.
- Suspected capability gap: branch/MR workflow lacked an explicit readiness
  gate independent of chat-session boundaries.
- Candidate persistence: `docs/harness/git-branching-policy.md`,
  `docs/harness/mr-review-policy.md`, `.agents/agents/mr-agent.md`,
  `docs/harness/requirement-development-command.md`.
- Generality: applies to all work and bugfix branches.
- Status: accepted
- Owner: mr-agent

## 2026-07-15 feature-owned-task-number

- Signal: User clarified that each feature corresponds to one task number, and
  work branches under that feature reuse the same task number.
- Evidence: The prior command design allocated task numbers as if work branches
  or development attempts could represent separate tasks.
- Frequency: first explicit task-number ownership correction, high process
  impact.
- Impact: commit history, branch names, MR routing, and release evidence could
  become fragmented by work branch instead of feature.
- Suspected capability gap: branch policy and requirement start command did not
  bind the owning `TurInv-###` or `TurFro-###` task number to the feature
  branch.
- Candidate persistence: `docs/harness/git-branching-policy.md`,
  `docs/harness/mr-review-policy.md`, `.agents/agents/mr-agent.md`,
  `harness/startup/start-requirement-development.ps1`.
- Generality: applies to all future product and harness features.
- Status: accepted
- Owner: mr-agent

## 2026-07-15 correction-to-capability-loop

- Signal: User observed that self-learning did not turn a correction into
  framework capability.
- Evidence: After the user corrected shallow agent-practice reuse, the harness
  recorded learning but did not itself identify and solidify the missing
  correction-to-capability behavior.
- Frequency: first explicit instance, high importance.
- Impact: self-learning could become passive documentation instead of framework
  growth.
- Suspected capability gap: missing rule requiring user corrections to produce
  failure attribution, capability extraction, persistence patch, and replay
  check.
- Candidate persistence: `docs/harness/self-learning.md`,
  `.agents/agents/harness-learning-agent.md`, `docs/harness/harness-evolution.md`.
- Generality: applies to all future user corrections.
- Status: accepted
- Owner: harness-learning-agent
