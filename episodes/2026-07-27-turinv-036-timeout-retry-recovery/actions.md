# Actions

- Added `ResiliencePolicy`, `ResilienceExecutor`, `CircuitState`, snapshot, and
  stable timeout/unavailable exceptions.
- Added policy and executor tests for retries, exhaustion, open/fast-fail,
  half-open recovery, concurrent probe admission, redaction, and timeout.
- Corrected double failure counting and a Java-style false positive in the
  mutable test clock.
- Merged and pushed the primary work branch into the feature branch.
- Recorded the PowerShell wrapper comma-selector behavior and its direct-Maven
  workaround as a durable learning signal.
