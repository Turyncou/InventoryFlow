# InventoryFlow Frontend

This is the maintainable browser application foundation for InventoryFlow.
It uses React, TypeScript, and Vite so later features can add routes,
components, API clients, and tests without replacing the first UI slice.

## Run Locally

```powershell
cd frontend
npm install
npm run dev
```

The Vite development server proxies `/api` to the InventoryFlow Spring Boot
service at `http://localhost:18080`, which keeps it separate from the RAG
project using port 8080. Override the target without changing source files:

```powershell
$env:INVENTORYFLOW_API_TARGET = "http://localhost:8080"
npm run dev
```

Use `npm run build`, `npm run typecheck`, and `npm test` before handoff.

The console starts with explicit demo data and shows a recoverable error when
the backend is unavailable. It does not hide failed business operations.
