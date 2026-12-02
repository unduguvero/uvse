# Transaction integrity and idempotency

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

Every command carries actor, source scope, resource IDs, operation ID and an idempotency key. Scope keys to tenant/actor/operation as appropriate; persist canonical request digest and committed response. Identical retry returns original result, changed payload with same key is rejected. Use stable business keys for worker-generated actions (obligation per cycle/member, split per obligation, payout per cycle, penalty per obligation, strike per member/cycle, maturity per account/term). Never rely only on client-generated IDs. Keep unique constraints in PostgreSQL and ensure retry-safe transactions.

A durable audit and transaction lineage links original request, approvals, consent version, held funds, postings, provider references, reversals, receipts and outbox records. A tamper-evident chain or integrity verification may extend existing trust infrastructure; it must not substitute for double-entry or authorization. Persist evidence without secrets, raw PINs, unnecessary identity documents or provider credentials. Correlation IDs propagate across workers and adapters.

Concurrency: lock resources in consistent order; recheck eligibility and holds under transaction; retry serialization/deadlock errors safely; use bounded retries. For external requests, commit intent before network call, use stable provider reference, classify ambiguous response as pending investigation. Do not retry ambiguous payouts as a new payout. Outbox delivery is at least once; consumers deduplicate. Reconciliation detects duplicate/omitted entries. Test lost response after commit, duplicate callback, reordered events, crash before/after external call, lease expiry and simultaneous approval/execution.
