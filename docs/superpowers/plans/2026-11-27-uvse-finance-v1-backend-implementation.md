# UVSE Finance and Grow v1.0 backend implementation plan

**Status:** In progress · **Baseline:** 2026-11-27 · **Authority:** `docs/finance/`

## Goal and constraints

Implement and verify P0–P9 from the API-first roadmap while preserving all 97 approved decisions. The `uvse-api` remains the only financial authority. Keep web/mobile code, browser acceptance, Android device E2E, live providers, production money movement and production deployment deferred. Do not change persistent `uvse_e2e`; use only the guarded disposable PostgreSQL fixture. Do not invent production limits, schedules, rates, custody, provider, approval or legal values. Keep every unsupported live path disabled until its required configuration and approval exist.

## Execution sequence

1. **P0 — discovery:** audit repository/workspace instructions, seven local checkouts, API routes/domains/schema/migrations/workers/CI/tests. Map every decision ID to current code and tests. Record exact local SHAs, evidence, unresolved interpretations, implementation gaps and verification limits.
2. **P1 — foundation:** retain and close gaps in exact minor-unit money, double-entry journals, account ownership/scope, holds, authorization, effective-dated policy snapshots, audit and transactional outbox. Add a durable, idempotent PostgreSQL job/schedule primitive with lease fencing, retries, recovery and focused migration/concurrency/crash tests where the current event outbox does not meet the worker specification.
3. **P2 — wallet:** converge transfer/deposit/withdrawal/fee/reversal flows on approved policy defaults, verified destinations, configurable limits, scoped approvals, retained holds, sandbox provider callbacks and provider reconciliation. Keep unapproved numerical limits and live settlement disabled.
4. **P3 — community and contributions:** model requirements/grace and explicit activation-fee exception; add product-specific obligations, policy snapshots, deterministic collection, 50/25/25 MGR allocation only on full individual funding, 100% other allocations, separate Group General Funds penalties, waivers and refunds.
5. **P4 — MGR:** add immutable auditable random recipient order, round/cycle snapshots, one active rotation, new-member/exit/low-participant handling, due/recovery/strike lifecycle and automatic payout after pot, recipient-obligation and integrity checks. Treat the unresolved fallback-versus-personal-payment interpretation for L03 as disabled until explicitly settled; never bypass the recipient check.
6. **P5 — savings and goals:** implement personal/org accounts, restrictions, maturity/rollover, product policy, calendar-year cross-goal withdrawal quota, completion exemption, emergency exceptions and concurrent quota tests.
7. **P6 — programs/welfare/subscriptions:** implement program visibility/enrollment, terms/mandates, milestones/expenditure verification, ring-fenced welfare, disbursement/refund/reallocation rules and versioned recurring CBO subscription jobs. Matching grants remain disabled absent an approved funded program.
8. **P7 — capital/investment:** implement member-attributed shares, aggregate/residual reporting, approved purchase/redemption/dividend workflows and an investment catalogue. Keep share transfer and real-money investment disabled pending legal/product authorization.
9. **P8 — lending:** implement secured loan/guarantee domain, collateral locking, product/borrower eligibility, approval and proportional recovery. Keep lending disabled pending approved terms and readiness.
10. **P9 — backend closeout:** run migration/drift checks, API and PostgreSQL E2E, concurrent command/worker replay, security/isolation, financial invariants, provider sandbox, recovery/restart and reporting tests; reconcile OpenAPI and backend readiness evidence. No frontend integration before this gate.

## Implementation method

- Work in a dedicated `uvse-api` feature worktree, without changing its canonical checkout.
- Use focused schema/domain/API/worker slices; inspect callers and graph impact before broad edits.
- For persistence changes, use the explicit guarded local `uvse_foundation_test` database only. Tests that skip due to a missing disposable URL are not passing evidence.
- For each PR-sized slice, update the 97-row matrix with exact source/test evidence, update the finance readiness and backlog, and preserve historical approval records.
- Use sandbox/synthetic fixtures only. Never make a provider call or real-money action during verification.

## Task 1: P1 durable PostgreSQL job primitive

**Authority:** `docs/finance/operations/DURABLE_WORKERS.md`, `docs/finance/implementation/IMPLEMENTATION_ROADMAP.md`, API repository ownership and migration rules.

1. Write PostgreSQL tests first for stable-key enqueue/idempotency, caller-owned transactions, bounded claims, `SKIP LOCKED` competing workers, expired-lease reclaim, stale-token ack/retry rejection, exponential bounded backoff, dead-letter and state surviving new sessions.
2. Run the new tests against the separately created loopback disposable `uvse_foundation_test`; confirm the expected failure before adding production code.
3. Add an owned reference-only durable job table and migration, then the smallest enqueue/claim/complete/retry service needed by those tests. Do not store secrets or arbitrary user/provider payloads. Keep job effects outside claim transactions and commit business effect plus completion under the same explicit transaction where the handler executes.
4. Add migration ownership and rollback/re-upgrade coverage. Keep Celery and existing outbox behavior intact; this task does not enable or deploy workers.
5. Run the focused durable-job PostgreSQL tests, current API static/architecture checks and `git diff --check`. Record exact output and update K03/K04 evidence/status without claiming broader worker acceptance.

**Expected:** competing claims are disjoint; stale leases cannot acknowledge or retry; retries use database-persisted attempt counts and deterministic bounded delay; stable keys produce one job; unsafe payloads and invalid bounds fail closed; all changes are in the isolated API feature worktree.

## Task 2: P1 durable schedule and worker envelope

**Authority:** `docs/finance/operations/DURABLE_WORKERS.md`, P1 roadmap, API job ownership and migration rules.

1. Write PostgreSQL tests first for persisted worker identity, monotonically increasing lease fencing generation, lease heartbeat/extension, bounded priority ordering, correlation ID, payload schema version, and result-reference-only completion.
2. Add a typed durable schedule cursor with explicit start and interval; test stable occurrence keys, transactional job materialization, bounded catch-up that leaves backlog due rather than skipping deadlines, schedule pause/resume, persistence across sessions and concurrent schedulers.
3. Run tests against the fresh disposable PostgreSQL instance; confirm expected failure before production changes.
4. Add an owned additive migration and extend the job service with owner/fence/heartbeat and typed completion references. Keep the reference-only data contract; no arbitrary or sensitive payloads.
5. Add schedule create/update/pause/materialize functions with an explicit caller-owned transaction. Catch-up is bounded per poll, persists the cursor and advances only for occurrences actually enqueued. No provider or other network call inside a database transaction.
6. Add migration ownership, rollback/re-upgrade coverage and focused concurrency/recovery tests. Keep Celery and outbox delivery unchanged; do not deploy or enable workers.
7. Run focused PostgreSQL/migration tests, all API static/architecture checks and `git diff --check`; update backlog, matrix and readiness without marking K03/K04 accepted.

**Expected:** stale worker generations cannot heartbeat/complete/retry, schedule replay creates one job per occurrence, catch-up is resumable without deadline loss, and completing an effect can retain only a typed result reference.

## Task 3: P1 Foundation-owned general wallet

Implement the approved Foundation operational wallet using the existing organization-scope and ledger ownership model. Keep it separate from Member, Group, CBO and Branch wallets. Add PostgreSQL coverage for root-scope provisioning, idempotency and owner separation; add an additive migration that preserves existing wallet rows and refuses a destructive downgrade while Foundation wallets exist. Do not add spend APIs, alter transfer eligibility or enable production movement.

## Task 4: P1 branch-scoped eligibility policy foundation

Add a versioned immutable Branch policy record for the independent optional KYC and activation-fee requirements, with no enabled production default and no hard-coded grace duration. Record the notified effective date and derive the enforcement effective date from the configured duration. Add scoped policy service tests for all toggle combinations, scheduled effectiveness, branch isolation, audit evidence and immutability. Do not enforce restrictions or create the activation-fee workflow in this slice; those require the P3 operation matrix, notices, membership snapshots and obligation integration.

## Task 5: P1 durable-worker operational snapshot

**Authority:** `docs/finance/operations/DURABLE_WORKERS.md`, the P1 backlog, API job ownership and read-only monitoring contract.

1. Write PostgreSQL tests first for pending/due/retrying/dead-letter queue counts by job type, active and expired leases, oldest due age, expired-lease age, enabled overdue schedules and oldest schedule lag.
2. Ensure the snapshot excludes subject IDs, dedupe keys, correlation IDs, result references, worker identifiers, payloads and error details; only validated job-type labels and aggregate metrics may be returned.
3. Use one caller-supplied database-clock value for the aggregate query; keep it read-only and migration-free. Integrate the metrics into the existing worker-monitor CLI without claiming durable workers are deployed or marking the queue healthy.
4. Do not add alert thresholds, operator mutation controls, worker processes, scheduling changes or product handlers in this task; those require separately scoped policy and integration work.
5. Run the new disposable-PostgreSQL tests, existing monitoring coverage, API static/architecture checks and `git diff --check`; update worker backlog/matrix/readiness with the exact limits of this snapshot.

**Expected:** metrics are deterministic against an injected clock, future jobs/schedules do not appear due, expired leases and overdue schedules are visible, and CLI output contains no member or job-level identifiers.

**Ruling (2026-11-27):** insert this P1 slice before P2 because the approved implementation backlog still requires worker health/queue-depth/lag/dead-letter visibility, while the existing monitoring CLI covers only legacy reminder/email work. Keep this slice read-only and threshold-free because no durable-worker alert thresholds or operational control policy is approved. Cost if wrong: this adds one focused task before wallet/provider work, but avoids treating a persisted queue as monitored or deployed.

**Task 5 findings:** API commit `191a871e26719af9db7d73f5b8fe2bff2265731d` adds a migration-free, read-only aggregate query grouped by validated job type, including pending/due/retrying/dead-letter counts, active/expired lease counts, overdue enabled schedules and oldest due/heartbeat/expired-lease/schedule ages. The legacy monitor emits JSON aggregates and labels its health scope as contribution/email workers; durable metrics do not affect health status. TDD produced the expected initial import failure, then `tests/test_worker_monitoring.py` plus the existing read-only monitor integration passed **3 PostgreSQL tests** on the disposable database. Ruff, format (427 files), mypy (228 source files), pyright (0 diagnostics), architecture and diff checks passed. No alert thresholds, operator controls, deployed workers, product handlers or migration were added.

## Task 6: P1 fenced durable handler execution

**Authority:** `docs/finance/operations/DURABLE_WORKERS.md`, the P1 backlog, existing transactional audit/ledger/outbox services and durable lease contract.

1. Write PostgreSQL tests first for a stale lease being rejected before the handler, a lease expiring during a handler, and handler exception rollback.
2. Execute only after locking and validating the current lease generation/owner/token; recheck lease validity after the handler and before completion.
3. Require the handler to run with the caller-owned transaction, return only an optional typed result reference, and use existing audit, ledger and outbox helpers in that same transaction. Isolate handler changes in a savepoint so failures cannot be caught and committed with partial financial effects.
4. Keep external network calls out of the transaction; provider intent/dispatch/reconciliation stays in separate jobs and outbox stages. This task does not register product handlers or deploy workers.
5. Test journal, audit, outbox and job completion rollback/commit together on disposable PostgreSQL; rerun durable-job concurrency tests and API static/architecture checks.

**Expected:** stale or expiring generations produce no domain effect; successful handlers persist effect/audit/outbox/result/completion atomically; handler exceptions leave the job leased and all handler writes rolled back even if the caller handles the exception.

**Task 6 findings:** API commit `29590e6f55c1cecb416d537ba733b384d55944ef` adds `execute_job`. It locks and checks the lease generation/owner/token before handler invocation, rechecks the database clock before completion and wraps handler writes in a savepoint. The test deliberately catches a simulated handler crash inside the caller's outer transaction and verifies no journal, audit or outbox records escape. A second test advances the injected clock past the lease during the handler and verifies every effect is rolled back. `tests/test_durable_job_execution.py`, `tests/test_durable_jobs.py`, `tests/test_worker_monitoring.py` and existing monitor integration passed **22 PostgreSQL tests**; static/architecture checks passed. Handlers must remain database-only; product registration, actual event triggers and deployed workers are out of scope.

## Task 7: P2 wallet and provider flows

Implement approved baseline wallet policies, verified destinations, restriction and limit checks, request holds, dispute/reversal and external statement reconciliation; keep unapproved values and live provider behavior disabled. Use focused unit tests before API/PostgreSQL concurrency tests. Do not start until Task 1 and P1 verification pass.

**Task 7 first slice findings:** API commit `8c989d6` implements member-initiated same-Foundation transfer lookup and eligibility for active member, Branch, CBO and Group wallets. Browseable members remain CBO-scoped; exact recipient identifiers can resolve elsewhere in the sender's Foundation. Quote, allocation, request revalidation and posting are covered, and cross-Foundation member lookup/quote is denied. `tests/test_signup_http.py` passed 59 PostgreSQL tests on a separate tmpfs-only PostgreSQL 17 container; the named-volume Finance container was not used. Ruff, formatting, mypy (228 files), Pyright, architecture and diff checks passed. Code Review Graph does not link the HTTP-to-handler path statically; endpoint integration tests are the evidence. This is only one B04 slice: restrictions, organization-source cross-scope eligibility, verified destinations, limits, provider costs, reconciliation and disputes/reversals remain open; Task 7 remains in progress.

## Tasks 8–14: P3–P9 backend domains

Execute the corresponding P3–P9 sections in `docs/finance/implementation/UVSE_FINANCE_IMPLEMENTATION_BACKLOG.md` in dependency order. Each phase is a separate task with tests-first implementation, migration/rollback and PostgreSQL verification where applicable, matrix/readiness update and explicit exit evidence. Do not begin P10 until P9 is accepted.

## Current checkpoint

P0 source audit is complete at local `uvse-api` main `a26ea19f8e13ff9c5639b90f9f6d55f052a0c2e4`; all 97 IDs are traced. P1 reference-job and schedule foundation is locally committed as `1a60f44` and `0689420`; Foundation general-wallet support is committed as `582a375d22caea227a8e24687cc8d0289cee6624`; Branch-scoped eligibility policy foundation is committed as `188eeb353bd2a0ca95329fba73d0b593d7e45e48`; read-only durable queue/schedule monitoring is committed as `191a871e26719af9db7d73f5b8fe2bff2265731d`; fenced transactional job execution is committed as `29590e6f55c1cecb416d537ba733b384d55944ef`; P2 B04 member-initiated same-Foundation transfer slice is committed as `8c989d6`. The combined finance eligibility, ledger, migration, ownership and registry checks passed 57 PostgreSQL tests; the new durable-job/effect/monitoring tests passed 22 PostgreSQL tests; `tests/test_signup_http.py` passed 59 PostgreSQL tests for the P2 transfer slice; current static/architecture checks pass. Product handler registration, notice delivery, Branch Admin API authorization, member snapshots, enforcement, durable worker deployment/alert policy and product-account taxonomy remain open. P2–P9 implementation and acceptance remain open; production is NO-GO.
