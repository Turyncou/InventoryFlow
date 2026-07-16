# Self-Learning Review

## Task

Solidify high-concurrency and high-availability testing expectations.

## Evidence

The user corrected the project direction: high-concurrency/high-availability
systems require pressure and other specialized tests, not only functional
correctness tests.

## What Worked

Existing harness routing made it clear that verification and testing-agent
guidance were the right durable surfaces.

## Friction

The previous testing guidance mentioned concurrency but did not distinguish
load, stress, soak, spike, fault recovery, performance regression, or
production-equivalent database verification.

## Capability Gap

The harness lacked an explicit ability to classify high-concurrency system
testing beyond deterministic concurrency unit or integration tests.

## Capability To Solidify

Future agents must decide whether a change needs concurrency correctness,
pressure, stability, fault, or release-readiness testing, and must record
deferred tests explicitly.

## Generality

This applies to Java implementation, testing, MR review, release readiness, and
future executable test tooling.

## Proposed Persistence

Persist the capability in `docs/standards/high-concurrency-testing.md`, route it
from `docs/harness/context-map.md`, and make `.agents/agents/testing-agent.md`
responsible for applying it.

## Replay Check

For a future payment callback or stock reservation change, the testing agent
will now read the standard and must mention load, stress, soak, spike, fault, or
performance regression tests as run, not applicable, or explicitly deferred.

## Safety Check

The change strengthens verification expectations and does not weaken sandbox,
branch, review, or authority rules.

## Decision

`solidify`: update standards, context routing, and the testing agent now.
