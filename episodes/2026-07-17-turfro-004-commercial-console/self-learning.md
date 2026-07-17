# Self-Learning Review

## Task

`TurFro-004` commercial-grade operator console and browser acceptance setup.

## Evidence

The first axe run exposed real contrast and landmark defects. After targeted
CSS and semantic fixes, all desktop/mobile E2E and axe checks passed. Vitest
also exposed an incorrect test discovery boundary and was restricted to source
unit tests.

## What Worked

- Role-based Playwright flows covered linked inventory/order context,
  responsive navigation, and ledger interaction.
- API mocking made browser acceptance deterministic and independent of the
  local backend process.
- axe findings were treated as implementation defects rather than suppressed.

## Friction

The initial preview served a stale build after CSS edits, and Vitest scanned
the E2E directory. Both were process/configuration gaps.

## Capability Gap

Frontend acceptance needs an explicit build-before-preview rule and separate
unit/E2E discovery boundaries.

## Capability To Solidify

Every browser acceptance setup must define the preview artifact lifecycle,
test-project boundaries, desktop/mobile projects, and an accessibility scan.

## Generality

Reusable for all InventoryFlow frontend features; not a backend rule.

## Proposed Persistence

Refine the existing frontend acceptance and verification guidance rather than
adding another skill. The concrete configuration is now the project example.

## Replay Check

Future `TurFro` work will run `npm run build` before preview-based E2E and
`npm test` will not import files under `frontend/e2e`.

## Safety Check

No system files were changed, no external project container was used, and no
protected branch was pushed.

## Decision

`refine`: retain existing frontend standards and UI acceptance capabilities;
use this episode as evidence for their routing and test-boundary refinement.

## Capability Pool Audit

| Capability | Owner | Result | Evidence / follow-up |
| --- | --- | --- | --- |
| Frontend standards | `.agents/skills/common/checking-frontend-standards` | keep | Hook passes after build/type/unit checks. |
| UI acceptance | `.agents/agents/ui-acceptance-agent.md` | refine | Playwright + axe configuration now exists and passes on desktop/mobile. |
| Verification before completion | `.agents/skills/common/verification-before-completion` | keep | Fresh command evidence recorded above. |
| Self-learning and capability audit | `.agents/agents/harness-learning-agent.md` | keep | This review records the required pool audit. |
