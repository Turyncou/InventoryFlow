# Plan

- Replace encoding-sensitive Chinese regex literals with ASCII-safe Unicode escapes.
- Run the actual requirement-start script in no-branch mode with a Chinese frontend request.
- Merge the bugfix into `release/0.1.0`, then retry the requested frontend start flow.
