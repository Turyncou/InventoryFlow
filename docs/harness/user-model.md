# Dialectical User Model

This file records user preferences as evidence-backed, bounded, and revisable
working assumptions.

Do not store secrets, private personal data, or unsupported personality claims.

## Entry Template

```md
## Preference: short-name

- Observation:
- Evidence:
- Boundary:
- Confidence: low | medium | high
- Counterexample:
- Last reviewed:
- Status: active | retired
```

## Active Preferences

### Preference: autonomous-git-with-approval

- Observation: The user prefers agent-managed branch, commit, and push flows.
- Evidence: The user requested autonomous `add`, `commit`, and `push`, plus branch-policy enforcement.
- Boundary: Agents must not push to `main` or `master`; dangerous full-access actions must keep approval prompts enabled.
- Confidence: high
- Counterexample: If the user asks to pause automatic Git operations, this preference is suspended.
- Last reviewed: 2026-07-15
- Status: active

### Preference: feature-branches-own-functionality

- Observation: The user wants `feature/*` branches to represent functional streams and `work/*` branches to represent development branches.
- Evidence: The user explicitly prohibited creating a `work/*` branch from another `work/*` branch.
- Boundary: Transitional repair work may merge existing stacked work branches into the correct feature branch, but new work must start from `feature/*`.
- Confidence: high
- Counterexample: If the user explicitly authorizes an emergency stacked work branch, record it as an exception.
- Last reviewed: 2026-07-15
- Status: active
