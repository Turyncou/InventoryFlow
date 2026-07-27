# TurInv-036 Timeout, Retry, and Recovery Contracts

## Decision

Add a small synchronous resilience component under `resilience/`. It models a
single named dependency and owns retry limits, circuit state transitions, and a
safe status snapshot. It has no database, network, or distributed state
dependency, matching the current MVP infrastructure boundary.

## Components

- `ResiliencePolicy`: immutable validated limits for attempts, delay, failure
  timeout, failure threshold, and open-state cooldown.
- `ResilienceExecutor`: invokes a `Callable`, applies bounded retries, and
  coordinates circuit transitions.
- `CircuitState`: `CLOSED`, `OPEN`, or `HALF_OPEN`.
- `ResilienceSnapshot`: safe operational state for a future health or metrics
  adapter.
- `DependencyUnavailableException`: stable fail-fast/exhaustion signal without
  returning upstream exception text to an API client.
- `DependencyCallTimeoutException`: internal timeout signal that is converted
  to the same unavailable contract and interrupts the worker task.

## State Rules

`CLOSED` permits calls. A terminal failure increments consecutive failures; the
threshold opens the circuit. `OPEN` rejects calls until the cooldown expires.
The first caller after cooldown transitions to `HALF_OPEN`; concurrent callers
remain rejected while the single probe is in flight. A successful probe closes
the circuit and resets failures. A failed probe reopens it and starts a new
cooldown.

Each attempt has its own `callTimeout`; a timed-out task is cancelled and the
executor may retry within the same bounded attempt budget. Retries are bounded
by `maxAttempts` and occur only inside one executor call.
The component does not retry `Error`, does not replay transactions, and does
not assume a business operation is idempotent.

## Verification

Unit tests cover retry success, retry exhaustion, threshold opening, fail-fast
behavior, half-open success, half-open failure, and snapshot redaction. No
high-concurrency database test is required because no database behavior changes;
the executor's single-probe rule is tested with concurrent callers.
