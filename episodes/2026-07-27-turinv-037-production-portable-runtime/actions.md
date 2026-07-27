# Actions

- Added Flyway PostgreSQL schema for product, inventory, order, payment, and
  ledger tables.
- Added multi-stage Maven/Node builds, runtime images, Nginx routing, Compose
  health checks, and `.env` template.
- Added a PowerShell production smoke flow.
- Fixed Docker frontend workdir so `npm ci` uses the lockfile.
- Fixed Alpine health check to use `127.0.0.1` instead of IPv6-sensitive
  `localhost`.
- Built both images, started the stack, ran smoke twice, and restarted
  PostgreSQL while verifying persisted product data.
