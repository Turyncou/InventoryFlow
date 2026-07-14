# Actions

## Files Changed

- Added `docs/harness/git-branching-policy.md`.
- Updated `AGENTS.md` with a branch/MR workflow map entry.
- Updated `.codex/rules/default.rules`.

## Decisions

- Denied explicit pushes to `origin main`, `origin master`, `origin HEAD:main`, and `origin HEAD:master`.
- Allowed explicit pushes to `work/*`, `feature/*`, and `release/*`.
- Did not deny every `git push` prefix because that would also block allowed work, feature, and release pushes.
- Documented MR review requirements because command rules cannot verify MR review state.

