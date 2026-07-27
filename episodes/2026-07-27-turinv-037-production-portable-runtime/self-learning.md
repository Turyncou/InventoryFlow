# Self-Learning Review

## Decisions

- Keep the repository-owned Compose pattern because it makes the runtime
  portable without importing another project's container or database.
- Keep the Maven mirror inside the build context because a clean Docker host
  cannot rely on the local `.mvn-cache`.
- Persist the two Docker lessons: build commands must run from the directory
  containing the copied lockfile, and container health checks should use an
  explicit loopback address when IPv6 binding is not configured.
- Do not claim full production readiness from Compose alone. Future capability
  work should cover secrets, TLS, backups, observability, and capacity evidence
  for the chosen deployment target.
