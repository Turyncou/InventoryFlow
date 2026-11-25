# Verification

- Synthetic `codex exec --json --ephemeral` completed and did not expose a turn ID on the terminal event.
- Synthetic app-server turn completed with correlated thread and turn IDs.
- `python -B -m unittest discover -s harness/memory/tests -v` passed all 14 tests.
- Desktop Hook invocation, agent identity isolation, and the full memory pipeline remain unverified.
- Public suite integration: 19 tests passed. One synthetic Codex pair passed 8/8 in each arm, with zero regressions and one fewer planned repeated step with memory.
- End-to-end integration: 27 tests passed. Codex parsed the project configuration and original Hook entries were preserved. The synthetic run staged the candidate without the hidden suite, then promoted v1 with two synthetic passes and skipped a later duplicate. No formal SQLite database was created.
- Real model credentials, formal hidden cases, desktop event delivery and full telemetry were unavailable or unverified in this run.
- All 30 memory tests passed. The runtime listed nine enabled and trusted memory hooks, a new-session probe captured SessionStart, and the formal store contained zero approved active entries.
- 33 tests passed after progressive disclosure. A seeded formal test store confirmed startup remains silent, retrieval respects scope, and agent roles access memory only after asking. The demo confirmed duplicate detection via a requested search.
- 37 tests passed. A native Codex session interrupted after startup triggered the local background watcher, matched its terminal record, and recorded blocked_generator_configuration. A test with a substitute generator staged exactly one candidate without reviewer credentials.
- Live generator, reviewer, and evaluator smoke requests all used gpt-6.2-sol from an observed Turn. Regression tests reject model substitution and unexpected tool activity.
- 39 automated tests passed. Isolated dispatcher replay using the real source model persisted one candidate, returned skipped after screening, and kept the approved store empty.
- Native development: completed, 43 memory tests passing, exact diagnostic lookup returned skipped. The trusted Stop Hook plus persisted Turn terminal triggered one real gpt-6.2-sol candidate. Screening did not find reusable evidence from tool metadata alone; no formal approval was created.
- 49 tests passed. Native Codex verification captured SessionStart, TurnStarted and an interrupted Turn terminal in version order, with no prompt text. Previously observed real development state rows retained their prior versions after migration.
- Evidence first-pass paired exercise reused the actual skipped TurInv-047 Turn and source model. Verified native patch paths and red/green/full results formed five bounded facts. Metadata-only remained valuable=false and evidence-enriched returned valuable=true with four checked fact references. Formal candidate and active records were unchanged.
- Isolated order lookup development passed 8 focused and 46 default Maven tests. Native Stop created one Turn job and four Session state versions. Automatic generation first failed with no detailed error. Retrying the same job and source model persisted a candidate screened as `skipped` on metadata-only evidence. The isolated store had zero approved memories.
- Independent development review reproduced two release gate issues. Added regressions for inactive/mismatched worktree scope and detected syntax errors. Both failed against the old code and passed with the gates enforced. All 51 memory tests passed after the fixes.
