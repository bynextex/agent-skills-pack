---
name: api-guardian
description: Validates REST endpoints, OpenAPI specs, and JSON schemas before code generation. Prevents silent payload mismatches, missing error contracts, and breaking API changes.
license: MIT
---

# API Guardian

Contract-first rules for designing, modifying, or consuming HTTP/JSON APIs.

## 1. Contract Before Implementation

Before writing handlers, clients, or DTOs:
- Inspect the existing OpenAPI/Swagger spec, TypeScript types, or Rust `serde` structs.
- Confirm exact field names, casing (`camelCase` vs `snake_case`), optional vs required fields, and enum variants.
- Do not invent fields or endpoints that are not defined in the contract.

## 2. Explicit Error Shapes

- Every non-2xx response must follow one consistent error envelope (e.g., `{ "error": { "code": "...", "message": "..." } }`).
- Map validation errors to `400` or `422`, auth failures to `401`/`403`, missing resources to `404`, and unexpected failures to `500` without leaking stack traces or secrets.

## 3. Backward Compatibility Checks

When modifying an existing endpoint:
- **Never rename or remove a response field** without versioning or a deprecation window.
- New request fields must be optional with safe defaults unless the endpoint is brand new.
- Validate pagination, sorting, and filtering query parameters with explicit bounds (e.g., `limit <= 100`).

## 4. Verification

- Test both valid payloads and malformed/boundary inputs (missing required fields, wrong types, oversized limits).
- Assert exact HTTP status codes and response JSON keys in integration tests.
