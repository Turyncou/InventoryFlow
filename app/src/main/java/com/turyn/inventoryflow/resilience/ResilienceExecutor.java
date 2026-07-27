package com.turyn.inventoryflow.resilience;

import java.time.Clock;
import java.time.Instant;
import java.util.Objects;
import java.util.concurrent.Callable;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

public class ResilienceExecutor {

    private final ResiliencePolicy policy;
    private final Clock clock;
    private CircuitState state = CircuitState.CLOSED;
    private int totalAttempts;
    private int consecutiveFailures;
    private Instant nextProbeAt;

    public ResilienceExecutor(ResiliencePolicy policy, Clock clock) {
        this.policy = Objects.requireNonNull(policy);
        this.clock = Objects.requireNonNull(clock);
    }

    public <T> T execute(Callable<T> operation) {
        Objects.requireNonNull(operation);
        int attempts = 0;
        while (attempts < policy.maxAttempts()) {
            beforeAttempt();
            attempts++;
            recordAttempt();
            try {
                T result = callWithTimeout(operation);
                recordSuccess();
                return result;
            } catch (Exception exception) {
                if (isHalfOpen()) {
                    reopen();
                    throw unavailable();
                }
                if (attempts >= policy.maxAttempts()) {
                    recordTerminalFailure();
                    throw unavailable();
                }
                waitBeforeRetry();
            }
        }
        throw unavailable();
    }

    public synchronized ResilienceSnapshot snapshot() {
        return new ResilienceSnapshot(
                policy.dependencyName(), state, totalAttempts, consecutiveFailures, nextProbeAt);
    }

    private synchronized void beforeAttempt() {
        Instant now = clock.instant();
        if (state == CircuitState.OPEN) {
            if (now.isBefore(nextProbeAt)) {
                throw unavailable();
            }
            state = CircuitState.HALF_OPEN;
        } else if (state == CircuitState.HALF_OPEN) {
            throw unavailable();
        }
    }

    private synchronized void recordAttempt() {
        totalAttempts++;
    }

    private synchronized void recordSuccess() {
        state = CircuitState.CLOSED;
        consecutiveFailures = 0;
        nextProbeAt = null;
    }

    private synchronized void recordTerminalFailure() {
        consecutiveFailures++;
        if (consecutiveFailures >= policy.failureThreshold()) {
            reopen();
        }
    }

    private synchronized boolean isHalfOpen() {
        return state == CircuitState.HALF_OPEN;
    }

    private synchronized void reopen() {
        state = CircuitState.OPEN;
        nextProbeAt = clock.instant().plus(policy.openDuration());
    }

    private <T> T callWithTimeout(Callable<T> operation) throws Exception {
        FutureTask<T> task = new FutureTask<>(operation);
        Thread worker = new Thread(task, "inventoryflow-resilience-" + policy.dependencyName());
        worker.setDaemon(true);
        worker.start();
        try {
            return task.get(policy.callTimeout().toNanos(), TimeUnit.NANOSECONDS);
        } catch (TimeoutException exception) {
            task.cancel(true);
            throw new DependencyCallTimeoutException(policy.dependencyName());
        } catch (InterruptedException exception) {
            task.cancel(true);
            Thread.currentThread().interrupt();
            throw exception;
        } catch (ExecutionException exception) {
            Throwable cause = exception.getCause();
            if (cause instanceof Error error) {
                throw error;
            }
            if (cause instanceof Exception failure) {
                throw failure;
            }
            throw new IllegalStateException("Dependency call failed.", cause);
        }
    }

    private void waitBeforeRetry() {
        try {
            long delayMillis = policy.retryDelay().toMillis();
            if (delayMillis > 0) {
                Thread.sleep(delayMillis);
            }
        } catch (InterruptedException exception) {
            Thread.currentThread().interrupt();
            throw unavailable();
        }
    }

    private DependencyUnavailableException unavailable() {
        return new DependencyUnavailableException(policy.dependencyName());
    }
}
