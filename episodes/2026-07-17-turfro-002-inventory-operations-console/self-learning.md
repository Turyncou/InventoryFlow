# Self-Learning

## Decision

`solidify` the frontend foundation and `signal` the missing browser runner.

## Capability Learned

Frontend work needs a real application boundary from its first feature:
framework entry, API client, shared types, test setup, build config, and
standards gate. A static page would create avoidable replacement work.

## Harness Improvement

The frontend standards hook now excludes `node_modules` and `dist`, runs npm
checks from `frontend/`, and avoids the Windows PowerShell 5.1 empty-property
failure in `package-lock.json` parsing. Future TurFro work inherits these gates.

## Open Signal

Add Playwright and axe to the frontend test harness before the next visual
feature is accepted for release.
