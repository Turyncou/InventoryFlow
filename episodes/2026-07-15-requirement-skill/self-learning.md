# Self-Learning

Decision: `solidify`.

The user found that `@start-requirement` was not discoverable as a Codex command.
The durable capability is to represent recurring project workflows as skills
when they should be discoverable by Codex skill lookup.

Future similar command requests should first decide whether the desired entry is:

- a native Codex slash command, which the project should not fake;
- a project conversation shortcut under `docs/harness/user-commands.md`;
- a Codex skill under `.agents/skills/`;
- a script or hook.
