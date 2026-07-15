# TurInv-013 Minimum Runnable Framework Design

## Goal

Build the smallest runnable Java backend foundation for InventoryFlow so later
features can add inventory, order, payment, cancellation, and ledger behavior on
a stable Spring Boot base.

## Scope

This feature creates the application scaffold only:

- a Maven-based Spring Boot application under `app/`;
- a local Maven runner that can download Maven into an ignored cache when Maven
  is not installed;
- a health endpoint proving the application starts;
- package boundaries for `product`, `inventory`, `order`, `payment`, and
  `ledger`;
- minimal tests for application context, health response, and package layout.

Business logic for stock freezing, payment confirmation, cancellation, and
ledger persistence is out of scope for this feature.

## Architecture

The application uses Spring Boot 3.5.3 with Java 17 source compatibility so it
can run on the installed Java 20 runtime while keeping broad compatibility. The
root application package is `com.turyn.inventoryflow`.

Package boundaries:

```text
com.turyn.inventoryflow
  health      # operational readiness endpoint
  product     # product/catalog boundary
  inventory   # stock and reservation boundary
  order       # order lifecycle boundary
  payment     # payment callback/idempotency boundary
  ledger      # inventory audit trail boundary
```

## Verification

Run from the repository root:

```powershell
app\mvnw.cmd test
```

The command must pass without requiring a globally installed Maven.
