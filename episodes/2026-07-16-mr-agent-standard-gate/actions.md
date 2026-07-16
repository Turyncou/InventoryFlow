# Actions

- Updated `docs/harness/mr-review-policy.md` with mandatory standards and CI
  gate rules.
- Updated `.agents/agents/mr-agent.md` so the MR agent must report gate results
  and cannot approve when evidence is missing.
- Updated branch and MR agent rules so completed features clean up merged
  `work/*` and `bugfix/*` branches after release merge.
- Updated branch lifecycle rules so `work/*` merges to `feature/*`, feature
  testing and acceptance happen on `feature/*`, `bugfix/*` is reserved for
  release fixes, and merged branches are deleted immediately after containment
  verification.
- Updated commit-message policy to require a Conventional Commits-style type
  inside the existing `TurInv-*` subject format.
- Updated `harness/hooks/inventoryflow-checks.ps1` to enforce the typed commit
  subject.
- Created this episode because the change affects future merge behavior.
