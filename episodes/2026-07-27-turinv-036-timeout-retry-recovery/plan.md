# Plan

1. Define validated timeout, retry, circuit, cooldown, and snapshot contracts.
2. Implement the executor with bounded attempts and a single half-open probe.
3. Add deterministic tests, then run Java style, compile, and full-suite gates.
4. Perform functional acceptance and self-learning review.
5. Merge the feature into `release/0.1.0` and remove merged branches.
