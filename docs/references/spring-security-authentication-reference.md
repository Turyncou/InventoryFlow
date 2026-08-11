# Spring Security Authentication Reference

## Source Record

- Source: Spring Security Reference, Authentication, Authorization, Password
  Storage, and PasswordEncoder chapters.
- Publisher: Spring.
- Retrieved: 2026-08-12.
- Confidence: high for the Spring Security servlet API and security model.

## Reusable Guidance

- Authentication establishes the caller identity; authorization decides whether
  that identity may access a request.
- `SecurityFilterChain` with `authorizeHttpRequests` is the request-level
  enforcement boundary. Public endpoints must be explicitly marked `permitAll`;
  protected endpoints must require authentication or a role/authority.
- Username/password authentication can be backed by a `UserDetailsService`.
  `PasswordEncoder` must be used for stored or configured passwords; sample
  default-password helpers are not production-safe.
- HTTP Basic is suitable as a bounded API integration baseline only when the
  transport is protected by TLS and credentials are supplied by deployment
  configuration. It is not a replacement for an external identity provider.

## InventoryFlow Application

Use the official Spring Security filter and authorization model for the first
security slice. Keep credentials outside source control, expose only health
checks publicly, and leave external identity federation, user lifecycle,
session management, and audit event storage for separate requirements.
