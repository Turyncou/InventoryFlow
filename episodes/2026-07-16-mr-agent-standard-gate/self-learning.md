# Self-Learning

Decision: `solidify`.

Signal:

- The user clarified that MR review must enforce project standards and CI
  evidence, not only assess design reasonableness.
- The user clarified that completed features should delete merged development
  branches to prevent branch growth.

Capability solidified:

- MR review now treats missing Java standards, syntax, test, build, CI, hook, or
  verification evidence as a merge-blocking condition when relevant files
  change.
- Feature completion now includes local and remote cleanup of merged `work/*`
  and `bugfix/*` branches after verifying their commits are contained in
  `feature/*` or `release/*`.
