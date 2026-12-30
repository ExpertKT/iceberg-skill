# Web / Backend / API Blind-Spot Lens

Consult this addendum alongside `SKILL.md` when auditing web apps, APIs, distributed services, or databases.

- **Data, time & contract mismatches**: UTC vs. local timezone drift, floating-point money/rounding errors, null vs. empty-string vs. missing-key semantics, pagination off-by-one/cursor drift, stale client/server API schemas.
- **Concurrency & failure modes**: race conditions (read-modify-write without locks/transactions), non-idempotent retries causing duplicate side effects, N+1 queries and missing indexes hidden by small test datasets, unbounded memory/payload growth, connection-pool exhaustion.
- **Auth, security & caching**: missing server-side authorization checks, stale cache invalidation across writes, leaking secrets/PII in logs or error payloads, CORS/CSRF assumptions that differ between localhost and production.
- **Deployment & observability**: cold-start latency, silent swallow of exceptions (`catch {}`), missing timeouts/circuit breakers on downstream calls, non-reversible database migrations, missing structured correlation IDs.
