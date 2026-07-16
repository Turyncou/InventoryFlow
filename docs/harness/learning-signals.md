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

No open signals yet.

## Accepted Signals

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
