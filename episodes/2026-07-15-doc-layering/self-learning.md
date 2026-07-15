# Self-Learning Review

## Task

Added layered documentation storage.

## Evidence

- User requested explicit documentation layers.
- Existing docs were organized by topic and would become harder to navigate as
  design, plans, and standards grow.

## Failure Attribution

The harness had navigation but no storage taxonomy for documentation lifecycle
or stability.

## Capability Gap

Agents lacked a rule for where to place new documents based on stability and
purpose.

## Capability To Solidify

Layer documentation into stable, standards, design, and plan directories, with
legacy compatibility during migration.

## Generality

Applies to all future documentation creation and migration.

## Proposed Persistence

- `docs/README.md`
- `docs/stable/*`
- `docs/standards/*`
- `docs/design/*`
- `docs/plans/*`
- navigation and harness routing docs

## Replay Check

For a future feature requirement, agents should store analyzed requirements in
`docs/plans/` first, then move durable design into `docs/design/<feature>/`
instead of adding an ad hoc file under `docs/harness/`.

## Safety Check

Does not weaken branch, review, sandbox, or verification policy.

## Decision

solidify
