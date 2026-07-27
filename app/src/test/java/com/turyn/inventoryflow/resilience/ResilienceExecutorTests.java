package com.turyn.inventoryflow.resilience;

import org.junit.jupiter.api.Test;

import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.ZoneOffset;
import java.util.concurrent.Callable;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.atomic.AtomicInteger;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertInstanceOf;
import static org.junit.jupiter.api.Assertions.assertThrows;

class ResilienceExecutorTests {

    @Test
    void retriesUntilTheDependencySucceeds() throws Exception {
        ResilienceExecutor executor = executor(3, 3, Duration.ZERO, Duration.ofSeconds(5));
        AtomicInteger calls = new AtomicInteger();

        String result = executor.execute(() -> {
            if (calls.incrementAndGet() < 3) {
                throw new IllegalStateException("transient");
            }
            return "ok";
        });

        assertEquals("ok", result);
        assertEquals(3, calls.get());
        assertEquals(CircuitState.CLOSED, executor.snapshot().state());
    }

    @Test
    void timesOutAStalledDependencyCall() {
        ResilienceExecutor executor = executor(1, 1, Duration.ofMillis(10), Duration.ZERO, Duration.ofSeconds(5));

        assertThrows(DependencyUnavailableException.class, () -> executor.execute(() -> {
            Thread.sleep(Duration.ofSeconds(5).toMillis());
            return "never";
        }));
        assertEquals(1, executor.snapshot().totalAttempts());
    }

    @Test
    void opensAfterTerminalFailuresAndRejectsWithoutCallingDependency() {
        ResilienceExecutor executor = executor(2, 2, Duration.ZERO, Duration.ofSeconds(5));
        AtomicInteger calls = new AtomicInteger();
        Callable<String> failingCall = () -> {
            calls.incrementAndGet();
            throw new IllegalStateException("downstream unavailable");
        };

        assertThrows(DependencyUnavailableException.class, () -> executor.execute(failingCall));
        assertThrows(DependencyUnavailableException.class, () -> executor.execute(failingCall));
        assertThrows(DependencyUnavailableException.class, () -> executor.execute(failingCall));

        assertEquals(4, calls.get());
        assertEquals(CircuitState.OPEN, executor.snapshot().state());
    }

    @Test
    void halfOpenSuccessClosesCircuitAfterCooldown() throws Exception {
        MutableClock clock = new MutableClock();
        ResilienceExecutor executor = executor(clock, 1, 1, Duration.ZERO, Duration.ofSeconds(5));

        assertThrows(DependencyUnavailableException.class, () -> executor.execute(() -> {
            throw new IllegalStateException("downstream unavailable");
        }));
        clock.advance(Duration.ofSeconds(5));

        assertEquals("recovered", executor.execute(() -> "recovered"));
        assertEquals(CircuitState.CLOSED, executor.snapshot().state());
        assertEquals(0, executor.snapshot().consecutiveFailures());
    }

    @Test
    void halfOpenFailureReopensCircuit() {
        MutableClock clock = new MutableClock();
        ResilienceExecutor executor = executor(clock, 1, 1, Duration.ZERO, Duration.ofSeconds(5));
        Callable<String> failingCall = () -> {
            throw new IllegalStateException("still down");
        };

        assertThrows(DependencyUnavailableException.class, () -> executor.execute(failingCall));
        clock.advance(Duration.ofSeconds(5));
        assertThrows(DependencyUnavailableException.class, () -> executor.execute(failingCall));
        assertEquals(CircuitState.OPEN, executor.snapshot().state());
    }

    @Test
    void allowsOnlyOneHalfOpenProbe() throws Exception {
        MutableClock clock = new MutableClock();
        ResilienceExecutor executor = executor(clock, 1, 1, Duration.ZERO, Duration.ofSeconds(5));
        assertThrows(DependencyUnavailableException.class, () -> executor.execute(() -> {
            throw new IllegalStateException("down");
        }));
        clock.advance(Duration.ofSeconds(5));

        CountDownLatch probeStarted = new CountDownLatch(1);
        CountDownLatch releaseProbe = new CountDownLatch(1);
        AtomicInteger calls = new AtomicInteger();
        Callable<String> probe = () -> {
            calls.incrementAndGet();
            probeStarted.countDown();
            releaseProbe.await();
            return "recovered";
        };

        ExecutorService pool = Executors.newFixedThreadPool(2);
        try {
            Future<String> first = pool.submit(() -> executor.execute(probe));
            probeStarted.await();
            Future<String> second = pool.submit(() -> executor.execute(probe));

            ExecutionException failure = assertThrows(ExecutionException.class, second::get);
            assertInstanceOf(DependencyUnavailableException.class, failure.getCause());
            releaseProbe.countDown();
            assertEquals("recovered", first.get());
            assertEquals(1, calls.get());
        } finally {
            releaseProbe.countDown();
            pool.shutdownNow();
        }
    }

    @Test
    void snapshotContainsOperationalStateWithoutFailureDetails() {
        ResilienceExecutor executor = executor(2, 1, Duration.ZERO, Duration.ofSeconds(5));

        assertThrows(DependencyUnavailableException.class, () -> executor.execute(() -> {
            throw new IllegalStateException("secret upstream details");
        }));

        ResilienceSnapshot snapshot = executor.snapshot();
        assertEquals("payment-provider", snapshot.dependencyName());
        assertEquals(CircuitState.OPEN, snapshot.state());
        assertEquals(1, snapshot.consecutiveFailures());
        org.junit.jupiter.api.Assertions.assertFalse(snapshot.toString().contains("secret upstream details"));
    }

    private static ResilienceExecutor executor(int maxAttempts, int threshold,
                                               Duration retryDelay, Duration openDuration) {
        return executor(Clock.systemUTC(), maxAttempts, threshold, retryDelay, openDuration);
    }

    private static ResilienceExecutor executor(Clock clock, int maxAttempts, int threshold,
                                               Duration retryDelay, Duration openDuration) {
        return executor(clock, maxAttempts, threshold, Duration.ofSeconds(1), retryDelay, openDuration);
    }

    private static ResilienceExecutor executor(int maxAttempts, int threshold, Duration callTimeout,
                                               Duration retryDelay, Duration openDuration) {
        return executor(Clock.systemUTC(), maxAttempts, threshold, callTimeout, retryDelay, openDuration);
    }

    private static ResilienceExecutor executor(Clock clock, int maxAttempts, int threshold,
                                               Duration callTimeout, Duration retryDelay, Duration openDuration) {
        return new ResilienceExecutor(
                new ResiliencePolicy("payment-provider", maxAttempts, callTimeout, retryDelay, threshold, openDuration),
                clock);
    }

    private static class MutableClock extends Clock {

        private Instant current = Instant.parse("2026-07-27T00:00:00Z");

        @Override
        public ZoneOffset getZone() {
            return ZoneOffset.UTC;
        }

        @Override
        public Clock withZone(java.time.ZoneId zone) {
            return this;
        }

        @Override
        public Instant instant() {
            return current;
        }

        void advance(Duration duration) {
            current = current.plus(duration);
        }
    }
}
