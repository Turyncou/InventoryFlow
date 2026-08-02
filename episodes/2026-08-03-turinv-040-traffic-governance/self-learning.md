# Self-Learning

- Keep the distinction between normal distribution traffic and overload traffic explicit in test thresholds.
- Keep local multi-instance verification isolated from the default developer stack and use a separate port/project name.
- Retain the vendor-neutral contract; defer provider-specific autoscaling until a deployment target is selected.
- Refine the validation tooling to emit per-instance distribution summaries directly from k6 in a later improvement.
