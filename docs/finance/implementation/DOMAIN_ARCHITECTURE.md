# Backend domain architecture

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Architecture strategy
Use existing uvse-api FastAPI/SQLAlchemy/Alembic/PostgreSQL structure as source of truth for technical paths. Start with read-only repository discovery; do not create competing services or replace working architecture. Modular monolith with explicit domain interfaces is recommended; durable worker process uses same application/domain services, not separate accounting logic. API, workers and admin actions share authorization and transaction services. Keep generated contracts synchronized with OpenAPI. Legacy undugufcms is non-operational reference only.

| Domain | Owns | Consumes / emits |
|---|---|---|
| IAM / organizations | actors, role bindings, tenant hierarchy | capabilities, membership/role events |
| Eligibility | branch rules, grace, KYC verification and activation obligations | membership and policy; eligibility decision |
| Ledger / integrity | journal, entry, posting reference, projections | authorized commands; committed postings |
| Wallet / payments | accounts, holds, destinations, intents, fee quotes, provider references | ledger, security, approvals; settlement events |
| Approvals | requests, steps, decisions, expiry | authority/policy, wallet reservation; approved/expired events |
| Contributions / funding | obligation, installments, allocations, penalties | wallets/ledger/policy; funded and allocation events |
| MGR | profiles, rounds, cycles, participant order, pots, strikes | obligations, scheduler; eligible payout, candidate |
| Savings / goals | products, accounts, terms, locks, goal counters | ledger, encumbrance, maturity events |
| Programs / welfare / subscriptions | enrollment, milestones, ring-fenced budgets, recurring obligations | contributions, approvals, matching/disbursement |
| Capital / investments | attributed position, residual, declarations, opportunities | ledger, consent, redemption/distributions |
| Lending / encumbrance | applications, guarantees, schedules, restrictions, recovery | savings/capital, approvals, ledger |
| Operations | outbox, jobs, reconciliation, reports, risk, audit | committed events and read models |

## Implementation constraints
Cross-domain monetary changes orchestrated in one database transaction using explicit services; no uncoordinated direct mutation of another domain's tables. Workers invoke same commands. Persist references and stable IDs, avoid circular service imports through typed contracts/events. Events are not a substitute for atomic accounting. Schema constraints for uniqueness, nonnegative amounts, tenant relationships and status transitions; migration safety for existing data, backfill preview and rollback/restore plan. No destructive migrations without explicit approval. Test PostgreSQL isolation and real migration path on fresh disposable and synthetic upgraded DBs. Use existing coding standards, dependency pins and CI commands; do not assume exact repository structure.
