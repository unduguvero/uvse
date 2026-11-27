# UVSE Finance v1.0 backend implementation backlog

**Baseline:** 2026-11-27 · **Authority:** `docs/finance/` · **Overall status:** P0 complete; P1 in progress; P2 in progress; P2–P9 not accepted

Every task below keeps the linked 97-decision IDs in [DECISION_TRACEABILITY_MATRIX.md](DECISION_TRACEABILITY_MATRIX.md). “Done” requires current-head code evidence, focused tests, PostgreSQL/migration evidence when persistence changes, and updated readiness. A disabled product still needs its sandbox domain, API, authorization and negative activation tests; “disabled” alone is not implementation completion.

## P0 — repository audit and requirement gap analysis

- [x] Read the complete Finance documentation package, repository instructions and CI/database safeguards.
- [x] Capture local SHA/branch/worktree baseline for all seven UVSE repositories; preserve the user-supplied untracked finance package.
- [x] Run focused non-database API baseline: 61 passed.
- [x] Finish row-by-row source and test trace for all 97 approved decisions; record conflicts and gaps without changing approved requirements.
- [x] Update structured readiness evidence, renderer output, and finance production gates without changing NO-GO.
- [x] Verify disposable PostgreSQL availability/guard before persistence tests; never target reusable `uvse_e2e`.
- [x] Resolve the repository-worktree bootstrap prerequisite: root `/.worktrees/` rules verified on all 17 audited repositories' fetched `develop`, `main` and `staging` refs; P0/lifecycle PRs are merged; `git check-ignore` accepted both SurfaceKit `develop` bases and temporary verification worktrees were removed.

## P1 — foundations

- [x] Preserve exact minor-unit parsing and full-payout half-up fee rounding; focused boundary tests and the published default quote path verify the approved calculations (B01, K05).
- [x] Add Foundation-owned general wallet provisioning with a distinct scoped ledger liability and history-preserving migration downgrade; local API commit `582a375`, PostgreSQL ledger/migration modules passed 40 tests, and static/architecture checks passed (B03).
- [ ] Reconcile remaining chart of accounts, account ownership and wallet kinds for share capital, savings, MGR cycle pot and Group General Funds; product-specific asset separation and accounting-owner contracts remain open (B03, D01, D05, I01, K06).
- [x] Add a reference-only durable PostgreSQL job record and caller-transaction enqueue, stable-key idempotency, fenced `SKIP LOCKED` claims/completion/retry, bounded exponential backoff and dead-letter; include owned migration, rollback/re-upgrade and PostgreSQL tests. Local API commit `1a60f44`, 12 focused PostgreSQL/migration tests passed.
- [x] Add persistent fixed-interval schedule cursors with stable occurrence keys, bounded catch-up that leaves backlog due, transactional enqueue, pause/resume, and multi-scheduler `SKIP LOCKED`; local API commit `0689420`, 18 focused PostgreSQL/migration tests passed.
- [x] Add immutable Branch-scoped eligibility policy records with independent KYC/activation-fee toggles, explicit configurable grace, notified effective date, derived enforcement effective time, audit references and optimistic versioning; local API commit `188eeb3`, 57 focused PostgreSQL/migration/ownership tests passed. The schema/service does not send notices or enforce restrictions.
- [x] Add a migration-free, read-only snapshot of durable queue counts by job type, due/retry/dead-letter counts, active/expired leases, oldest due/lease ages and enabled schedule lag. API commit `191a871`; the new snapshot and existing read-only monitor integration passed 3 focused disposable-PostgreSQL tests. This reports metrics only and does not claim a deployed worker runtime.
- [ ] Add approved alert thresholds, durable worker deployment/health checks, graceful process recovery and scoped operational controls; worker processes and product handlers are not deployed or enabled.
- [x] Add a fenced database-only handler executor that shares the caller-owned transaction with ledger, audit, outbox and completion; stale/expired leases are rejected and handler savepoints roll back partial writes. API commit `29590e6`; 22 focused durable-job, effect, monitoring and legacy-monitor PostgreSQL tests passed. Enqueue remains an explicit caller-transaction operation as verified in Task 1.
- [ ] Register product handlers and connect actual domain triggers, business idempotency, audit and outbox; no product handler or worker process is deployed.
- [ ] Add Branch Admin policy API authorization, notice delivery evidence, per-member policy/requirement snapshots, operation-class eligibility and restriction enforcement, activation-fee funding/allocation and scoped mandate lifecycle; cover alternate endpoint, provider and worker denial paths (A01–A06, L05, L10–L12).
- [ ] Keep migrations owned/allowlisted and validate via the disposable PostgreSQL fixture and Alembic drift checks.

## P2 — wallet and provider flows

- [x] Preserve the migration-seeded published baseline withdrawal fee: KES 0 through KES 200 inclusive; 2% of the full payout above KES 200, on top. Migration and quote-path tests verify the approved values (B01).
- [x] Support member-initiated transfers by exact recipient lookup to active member wallets and Branch/CBO/Group wallets across the same Foundation, with same-Foundation revalidation at quote and posting, zero fee, and split allocation coverage. Keep the browseable member directory CBO-scoped and retain organization-source/Branch Admin authorization scopes; API commit `8c989d6`, `tests/test_signup_http.py` passed 59 PostgreSQL HTTP tests. This implements the member-source slice of B04; B04 remains partial.
- [ ] Record provider charges separately from platform fee revenue when approved provider values exist; the current quote contract forces provider charge to zero (B02).
- [ ] Add verified destination records; enforce product/risk/status per-transaction, daily and monthly limits without inventing production numbers (B05–B06).
- [ ] Complete the source/destination operation restriction matrix for outstanding requirements and restricted wallets; preserve request holds and approval evidence and test independent approval boundaries (A01–A03, C01–C03).
- [ ] Match provider statements/status callbacks to intents, journal, fees and corrections; require independent correction approval and leave ambiguous provider outcomes held for reconciliation (B07, K03).
- [ ] Add governed dispute and compensating reversal for eligible internal transfers, respecting available funds and rights (B07).

## P3 — requirements, community finance and contributions

- [ ] Implement effective-dated branch requirements, notification/grace state, incoming-vs-outgoing restriction matrix, existing-commitment settlement, ordinary new-commitment block and audited exceptions (A01–A06, K05, L05, L11–L12).
- [ ] Implement activation-fee installment ledger flow and approved 300/300 destinations; keep it disabled by default and KYC independently disabled by default (A05–A06, L05).
- [ ] Implement member/group/CBO/branch/foundation and product-owned account aggregates without duplicating balances (B03, K06, K08).
- [ ] Implement obligation policy snapshots, product-specific funding timing, overpayment prevention, cancellation/source refund and deterministic collection ordering (D01–D04, L01).
- [ ] Add atomic MGR full-obligation 50/25/25 posting: member-attributed Branch capital, CBO savings, isolated cycle pot; do not post partial installments to those products (D01).
- [ ] Add dedicated Group General Funds, default full KES 100 overdue-obligation penalty once, configurable group governance change, reasoned approved waiver (D05–D07, F02, L04).
- [ ] Add six-hour authorized partial collection, notice + mandate validation, deterministic recovery cascade and one strike per delinquent cycle (F01–F06).

## P4 — Merry-Go-Round

- [ ] Generate and persist an unbiased auditable permutation per round; prevent re-generation, cherry-picking and repeated active rotation (E01–E02, E06).
- [ ] Implement next-round enrollment and governed current-round exit/settlement; handle participant count falling below two (E03–E04, E08).
- [ ] Keep cycle pots and obligations isolated, start scheduled cycles despite prior incomplete payout, preserve pending payouts and rights (E07, F09).
- [ ] Auto-payout immediately when the 25% pot is 100% funded, only after reconciled ledger, recipient eligibility and recipient’s own obligation checks; no administrator-created payout request as a release prerequisite (E05, L02–L03).
- [ ] Preserve L03; keep the payout path blocked where fallback/guarantee funding’s ability to satisfy “personally” is unresolved (L03).
- [ ] Implement collection, penalty, recovery, strike reset/review and group-governance + CBO confirmation eviction without changing group membership (F01–F09, L01, L04).
- [ ] Test multi-cycle schedules, missed worker windows, duplicate claims, crash/restart, recipient unpaid/restricted, pool isolation and controlled deactivation.

## P5 — savings and goals

- [ ] Implement personal/group/CBO savings and fixed-deposit account models, restrictions, maturity and explicit authorized rollover (G07–G09, L08, L12).
- [ ] Implement unlimited personal goals within configurable limits and target-completion settlement/extension/continued saving (G01, G05).
- [ ] Enforce three personal goal withdrawals per member across all goals per Africa/Nairobi calendar year, with race-safe reservation and approved emergency exceptions (G02–G04).
- [ ] Exempt full settlement of a completed goal; route incomplete closure after quota exhaustion through governed approval (L06–L07).
- [ ] Keep each interest-bearing product disabled until product-specific rates/terms and activation approval exist; test denied activation (G07, G09, L08).

## P6 — Grow programs, welfare and CBO subscriptions

- [ ] Implement Foundation/Branch catalogue publishing and CBO/Group proposals, open/invite/approval enrollment and accepted terms/mandates (H01–H03).
- [ ] Implement disclosed unused/excess fund/refund/reallocation policy and approved partial emergency disbursement (H04–H05).
- [ ] Add milestone/expenditure evidence and reconciliation before matching grant disbursement (H06).
- [ ] Add versioned Foundation CBO subscription configuration; default approved KES 3,000 every four months; reminders/escalation without blocking existing funds (H07–H08).
- [ ] Track each scheduler/outbox action with stable keys and recovery tests.

## P7 — share capital and investments

- [ ] Add member-attributed shares and accurate Group/CBO/Branch aggregates with residual reconciliation (I01).
- [ ] Add direct share purchase at approved KES 500/unit and 100% destination allocation; keep member share transfer unavailable until legal rules exist (I02, I05).
- [ ] Add approved redemption restrictions/approval and declared-dividend ownership/eligibility formula as versioned policy; no invented values (I03–I04).
- [ ] Add risk-disclosed investment catalogue and eligibility checks; keep real-money investment disabled without approved opportunity and provider (I06–I07).

## P8 — loans and guarantees

- [ ] Add member loan/guarantee domain, one active loan/guarantee limits, collateral reservations and same-CBO guarantor scope with policy-gated Branch exception (J01–J05).
- [ ] Implement approved CBO → Branch/Foundation approval escalation, pricing/tenor policies and fail-closed product activation (J06–J07).
- [ ] Implement borrower asset recovery before proportional eligible guarantor recovery; verify consent, encumbrance and concurrency (J08).
- [ ] Keep real-money lending disabled until product terms, provider/custody, compliance and operational readiness are approved.

## P9 — backend closeout

- [ ] Run current-head full API CI command set and migration upgrade/drift/rollback against the disposable PostgreSQL target.
- [ ] Pass API HTTP E2E for every supported/disabled product, role/scope negative case, ledger conservation and restricted/incoming behavior.
- [ ] Pass PostgreSQL concurrency, duplicate command replay, row-lock race, policy snapshot, provider ambiguity and no-double-post tests.
- [ ] Pass durable worker schedule/restart/missed-slot/lease fencing/backoff/dead-letter/crash recovery tests.
- [ ] Pass M-Pesa sandbox reconciliation/exception/correction workflow; make no live provider request.
- [ ] Update readiness and traceability with exact commit, migrations, test commands/results, evidence and remaining open decisions. Keep production NO-GO unless separately authorized.

## P10+ — deferred by instruction

No web/mobile UI implementation, authenticated browser acceptance or physical Android E2E until P0–P9 backend verification is complete. API contracts may be generated during backend changes, but consumer integration is deferred.
