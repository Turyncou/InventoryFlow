# Self-Learning

## Trigger

The user identified repeated startup scanning as avoidable overhead.

## Decision

`solidify`

## Capability Gap

The harness had durable docs and hooks, but no startup context cache or stable
tool inventory to reduce repeated discovery work.

## Persisted Capability

- Startup collector and Codex wrapper scripts.
- Stable project tool inventory.
- Context map and AGENTS navigation entries.
- Local cache path excluded from Git.

## Future Improvement Rule

When repeated work shows missing startup context, update the collector and the
stable inventory in the same task if the information is durable.
