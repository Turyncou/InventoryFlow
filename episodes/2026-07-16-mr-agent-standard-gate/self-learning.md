# Self-Learning

Decision: `solidify`.

Signal:

- The user clarified that MR review must enforce project standards and CI
  evidence, not only assess design reasonableness.
- The user clarified that completed features should delete merged development
  branches to prevent branch growth.
- The user clarified the full promotion lifecycle: complete `work/*` branches
  merge to `feature/*`; feature-level test, functional acceptance, and UI
  acceptance happen before `feature/*` can merge to `release/*`; release bugs
  use `bugfix/*`.
- The user asked commit messages to identify the branch/work type such as
  feature, fix, or test, so the project adopted Conventional Commits-style
  types inside the existing TurInv format.

Capability solidified:

- MR review now treats missing Java standards, syntax, test, build, CI, hook, or
  verification evidence as a merge-blocking condition when relevant files
  change.
- Feature completion now includes local and remote cleanup of merged `work/*`
  and `bugfix/*` branches after verifying their commits are contained in
  `feature/*` or `release/*`.
- Commit subjects now require `TurInv-### <type> "summary"` with allowed
  types: `feat`, `fix`, `test`, `docs`, `ci`, `build`, `refactor`, `style`,
  `perf`, and `chore`.
