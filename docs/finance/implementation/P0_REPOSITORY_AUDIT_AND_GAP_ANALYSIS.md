# P0 repository audit and Finance v1.0 gap analysis

**As of:** 2026-11-27 · **Status:** P0 audit complete; decision-by-decision implementation remains in progress · **Authority:** UVSE Finance and Grow v1.0, all 97 approved decisions

## Scope and evidence rules

The complete 55-file `docs/finance/` package was reviewed, including the master specification, policy register, decision register, Codex master prompt, P0–P9 roadmap, decision matrix and durable-worker contract. All active workspace and repository `AGENTS.md` files were read. The 97 decision IDs A01–L12 are retained; this report does not reopen approvals or replace product-policy documents. The approved package overrides conflicting historical finance notes.

The audit is a local source review at the SHAs below. `origin/main` means the locally cached remote-tracking ref: no remote fetch was run in this audit, so remote drift is not asserted. “Gap” means no matching API implementation was identified in the audited checkout. “Partial” means relevant code exists but does not establish the complete approved behavior. The matrix contains all 97 approved decision IDs exactly once; missing or incomplete behavior is recorded as a gap, partial result or conflict without changing the approved text.

## Repository baseline

| Repository | Branch / local HEAD | Checkout state |
|---|---|---|
| `uvse` | `main` · `fa1270f9e8d5` | Existing user-supplied `docs/finance/` is untracked; preserved |
| `uvse-api` | `main` · `a26ea19f8e13` | Clean; matches locally cached `origin/main` |
| `uvse-web` | `main` · `fbefdc9b5375` | Clean; matches locally cached `origin/main` |
| `uvse-mobile` | `main` · `e7ccc786bc19` | Clean; matches locally cached `origin/main` |
| `uvse-nativekit` | `main` · `af026aa8aedf` | Clean; matches locally cached `origin/main` |
| `uvse-surfacekit` | `main` · `930dd9508ce1` | Clean; matches locally cached `origin/main` |
| `uvse-design-tokens` | `main` · `2885bc88550f` | Clean; matches locally cached `origin/main` |

The API is the only repository owner of ledger, finance APIs, payment settlement and authoritative authorization. Mobile owns client contracts/orchestration; Web business parity and general SurfaceKit host adoption are deferred. No frontend source was changed. No production or reusable E2E database was opened.

## API architecture inventory

At `uvse-api` HEAD `a26ea19f8e13ff9c5639b90f9f6d55f052a0c2e4`, the checkout contains 60 Alembic revisions, finance domain modules for money, ledger, wallets, holds, policies, requests, contributions, contribution programs, MGR and ledger-projection reconciliation, plus finance API journeys for quotes, transfers, deposits, withdrawals, callbacks, reversals, contribution programs and MGR. It also contains PostgreSQL inbox/outbox and email delivery services, bounded reminder/recurrence CLIs, two systemd timer pairs and read-only worker monitoring.

The Code Review Graph is current at this SHA: 3,069 nodes / 60,748 edges across 364 files. Its architecture view reports 11 communities and high cross-community coupling around API flows, organizational recovery and tests. The graph guided source navigation; source files and tests were checked directly.

### Existing capabilities to reuse

- Exact KES minor-unit parsing/formatting and overflow rejection: `src/uvse_api/domains/finance/money.py`.
- Balanced source-idempotent journal posting, wallet projections, row locks and caller-owned transaction requirement: `domains/finance/ledger/{models.py,service.py}`.
- Member personal wallets and Group/CBO/Branch general wallets, plus holds: `domains/finance/wallets/`, `domains/finance/holds/`.
- Versioned finance fee/approval policy storage, quote snapshots, approval tiers and request holds: `domains/finance/policies/`, `api/journeys/finance.py`, `finance_requests.py`.
- Sandbox Daraja adapter, callback capability validation, one-shot provider dispatch, payout status queries and payout-reversal flow: `integrations/payments/providers.py`, `api/journeys/finance_{deposits,payouts,reversals}.py`, `payment_callbacks.py`.
- Legacy contribution obligations/reminders; Grow contribution programs, recurring cycle snapshots, participant invitations, partial payments, Branch escrow, refunds, releases and MGR lifecycle: `domains/finance/contributions/`, `contribution_programs/`, `merry_go_round/` and their API journeys.
- Transactional audit/outbox, PostgreSQL inbox, encrypted Resend delivery, lease tokens, bounded retries/dead-letter and stale-lease fencing: `infrastructure/outbox/`, `domains/notifications/`.

These are source candidates, not full acceptance of the newly approved Finance v1.0 behavior. They must be tested against the current decision register.

## Requirement gap summary by decision range

The row-level results are in [DECISION_TRACEABILITY_MATRIX.md](DECISION_TRACEABILITY_MATRIX.md). This grouped summary highlights the most consequential gaps.

| IDs | P0 classification | Audit finding |
|---|---|---|
| A01–A03, A05 | Gap | Branch-scoped optional eligibility policy storage now exists on local P1 commit `188eeb3`, but there is no operation restriction evaluator, existing-obligation servicing mode, restricted inbound credit or KES 600 activation-fee installment workflow. |
| A04 | Partial | P1 policy storage records independent requirement toggles, configured grace and a notified effective date; Branch Admin API authorization and actual notice delivery/evidence remain absent. |
| A06 | Partial | Scoped KYC review exists independently. It is not tied to a Finance activation policy; exact Branch/delegate finance authorization needs trace and tests. |
| B01–B05, B07 | Partial | Quote/fee, internal transfer, wallet, encrypted destination, provider and reversal primitives exist. Exact minor-unit parsing and full-payout half-up fee rounding are covered by focused tests. The migration-seeded published fee policy matches the approved KES 200 threshold and 2% full-payout rate; verified destinations, product-specific wallets, same-Foundation transfer matrix and governed internal-transfer disputes/reversals remain incomplete. Foundation general-wallet provisioning was added later on the local P1 branch. |
| B06 | Gap | No per-transaction, daily and monthly product/risk/status limit policy was found. |
| C01–C03 | Partial | Versioned approval tiers, reservations and historical-person approver uniqueness exist. New scope/amount/risk matrix, self-approval escalation and end-to-end decision coverage need completion and PostgreSQL verification. |
| C04–C07 | Gap | No group-governance contribution/rotation policy-change workflow, next-round-only effective change, approved 72-hour default, or separate independently approved emergency override was found. The finance request constant is 24 hours. |
| D01 | Conflict | Current Grow payment posting credits the full individual contribution into Branch escrow; approved MGR allocation is 50% member-attributed Branch share capital, 25% CBO savings and 25% isolated cycle pot, atomically after each individual obligation is fully funded. |
| D02–D04 | Partial | Current program payments are bounded/idempotent and overpayment is rejected. Product-specific immediate vs completion allocation and source-wallet refund semantics need full integration tests and domain separation. |
| D05–D07 | Gap | Dedicated Group General Funds penalty account, full once-per-obligation penalty, reasoned waiver and group-configured default were not found. |
| E01–E04 | Partial | Weekly/monthly recurrence and cycle/participation snapshots exist. One-active-rotation, next-round enrollment, governed current-round exit and below-two-member settlement/deactivation are not evidenced. |
| E05, E06 | Conflict | Current MGR requires an Admin-created payout request and two scoped release approvals; approved behavior is automatic release after complete pot/recipient/integrity checks. The current approval request accepts a supplied participant order and assigns position 1 to its first item; it is not a server-generated unbiased random sequence. |
| E07–E08 | Gap/partial | Independent next-cycle scheduling despite an earlier incomplete payout and safe settlement/deactivation below two eligible participants are not established. |
| F01–F09 | Gap/partial | Reminder timers exist, but authorized six-hour partial auto-collection, overdue-first deterministic priority, penalties, recovery mandates/cascade, strike accounting/reset, governed eviction and preservation of all settlement rights are not implemented as the approved financial recovery workflow. |
| G01–G06 | Partial/gap | `personal_goal`/`organization_goal` contribution programs and release approvals exist. Cross-goal calendar-year quota (three), emergency exception accounting, full-completion exemption and race-safe quota behavior are absent. |
| G07–G10 | Gap/disabled | No savings/fixed-deposit interest, maturity/rollover or funded matching incentive domain was found. Matched contribution UI/program options are not proof of approved funded incentive accounting. |
| H01–H04 | Partial | Program proposal/approval, invitations, recurring contributions and refund paths exist, but Foundation/Branch catalogue ownership, accepted terms/mandates and disclosed excess-fund settlement rules are incomplete. |
| H05–H08 | Gap | Welfare is rejected by `ProgramProposal` validation (`tests/test_contribution_program_contracts.py`); partial emergency disbursement, verified milestone grant release and versioned recurring CBO subscriptions are absent. |
| I01–I07 | Gap/disabled | No share capital attribution/purchase/redemption/dividend or investment catalogue domains were found. Real-money share transfer and investment must remain disabled until approved rules/products exist. |
| J01–J08 | Gap/disabled | No loan/guarantee, collateral reservation, pricing, borrower/guarantor eligibility, controlled approval or recovery domain was found. Lending remains disabled. |
| K01 | Existing, verify | Daraja payment rail is disabled by default and live endpoints are rejected by provider tests. Current audit ran only non-database tests. |
| K02 | Gap | No authorized financial institution/payment-custody partner integration or production authorization evidence exists. |
| K03 | Partial | Reconciliation compares journal-derived wallet projections and holds. No M-Pesa statement import/match workflow or independently approved provider-correction queue was found. |
| K04 | Partial | PostgreSQL inbox and Resend email delivery exist; optional SMS/push is absent and workers are not shown as installed/monitored. |
| K05–K08 | Partial/gap | Fee/approval policies are versioned; no product-wide effective-dated policy snapshots exist. Wallet ownership and scoped reads exist, but collective-asset transfer/succession and fully proven record-level privacy remain open. |
| L01–L05 | Gap/conflict | Deterministic auto-collection priority, automatic MGR payout, personal recipient-obligation check, penalty and activation-fee restriction exception are missing; MGR currently waits for Admin approvals. |
| L06–L08 | Gap/disabled | Goal withdrawal exemption/exception and independent product interest flags are absent; all such product actions remain unavailable. |
| L09–L12 | Gap/partial | Permanent exit/succession settlement and member-capacity dual-role behavior are not traced; financial restriction/grace and restricted-wallet servicing need a dedicated policy model. |

## Critical implementation notes

1. **Do not port current MGR release assumptions unchanged.** The approved documents require 50/25/25 allocation after full individual funding, a pot equal to 25% allocations, random order, automatic payout and the recipient’s own obligation fully satisfied. Preserve L03. `OPEN_CONFIGURATION_AND_EDGE_CASES.md` explicitly says not to assume fallback/guarantee settlement satisfies the personal-payment condition. Keep that edge blocked from automatic release until the approved interpretation is represented safely.
2. **Do not turn missing production configuration into hard-coded defaults.** The approved policy register supplies fixed decisions (including KES 600 activation fee, KES 500 illustrative/default MGR amount, KES 100 default penalty, KES 3,000 / four-month subscription and 3x default collateral baseline) while leaving configurable production limits, interest, loan terms, grace period, custody/provider and other values unapproved. Persist only approved policy values and keep dependent products disabled pending the rest.
3. **Current payout expiry differs from approved policy.** `finance_requests.py::FINANCE_REQUEST_TTL` is 24 hours; the new policy register sets a 72-hour approval TTL default. The quote’s five-minute issuance expiry is a separate concern and must not be confused with decision expiry.
4. **Existing outbox is not the whole durable-worker contract.** The P1 feature branch now adds a reference-only job queue and fixed-interval schedule cursor with fencing, heartbeat, bounded catch-up and migration-history protection. Celery still has no tasks, product handlers are not connected to the queue, domain systemd timers cover recurring contribution cycles/reminders and email only, and operations docs say units are not installed/enabled. Monitoring and operational controls remain open.
5. **Reconciliation scope is narrower than K03.** `FinanceReconciliationFinding` currently supports only wallet/hold projection mismatch. This is not provider settlement reconciliation.

## Verification performed

- Code Review Graph minimal context, finance semantic searches and architecture overview at API HEAD `a26ea19f8e13ff9c5639b90f9f6d55f052a0c2e4`; graph was current at that SHA. The final matrix audit confirmed 97 unique IDs, with no missing or extra IDs.
- `uv run pytest -q tests/test_finance_money.py tests/test_finance_policies.py tests/test_finance_transfer_allocation.py tests/test_contributions_domain.py tests/test_payment_providers.py`: **61 passed**.
- P1 durable-job/schedule implementation was verified on local feature commit `0689420` (includes base `1a60f44`) in `/home/mianni/.local/state/codex-worktrees/uvse-api-finance-v1`; focused PostgreSQL/migration checks passed **18 tests**. This later work does not change the source-audit baseline above.
- P1 Foundation general-wallet support was added in local API feature commit `582a375d22caea227a8e24687cc8d0289cee6624`. `tests/test_finance_ledger.py` and `tests/test_foundation_migrations.py`: **40 passed** against the guarded disposable PostgreSQL fixture; includes account isolation/idempotency, migration drift and refusal to discard a persisted Foundation wallet. This does not complete B03 or establish transfer authorization/product-wallet readiness.
- API quote integration at `582a375d22caea227a8e24687cc8d0289cee6624`: `tests/test_signup_http.py::test_client_finance_quotes_snapshot_fee_and_source_approval_policy` passed against the guarded disposable database and applied the published seeded fee to a withdrawal quote. It does not establish end-to-end provider settlement.
- P1 eligibility foundation at local API commit `188eeb353bd2a0ca95329fba73d0b593d7e45e48`: combined finance-eligibility, ledger, migration, ownership and runtime-registry tests passed **57** against the guarded disposable PostgreSQL fixture. Tests cover all optional-toggle combinations, branch isolation, audit/versioning, grace effective boundaries, concurrent version creation, immutable published history and downgrade refusal. No Branch Admin route, notice delivery, per-member snapshot or financial restriction is claimed.
- P1 static checks passed: `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src/`, `uv run pyright` (0 diagnostics) and `uv run python scripts/check_architecture.py`.
- Guarded PostgreSQL tests used a newly created disposable PostgreSQL 17 container on loopback port 32768 and the isolated `uvse_foundation_test` database. Migration downgrade/re-upgrade was exercised inside per-test disposable schemas. The persistent `uvse_e2e` database was not accessed.
- Full API E2E, broader financial-integrity and authorization-isolation suites, provider sandbox settlement, worker process restart/monitoring, device acceptance and production acceptance remain unverified and are not marked passed.
- No application builds, provider calls, web/mobile E2E, live-money action or production deployment occurred.

## P0 exit and next steps

P0 is **complete**: all 97 decision rows are present exactly once, each row records its approved text, primary requirement source, current source/test evidence and honest gap status, and the full repository/architecture review and readiness records are complete. “No direct decision-specific test identified” is explicit evidence of a coverage gap, not an acceptance claim. P1–P9 implementation and acceptance remain in progress. The implementation backlog is [UVSE_FINANCE_IMPLEMENTATION_BACKLOG.md](UVSE_FINANCE_IMPLEMENTATION_BACKLOG.md).

Production remains **NO-GO**. The readiness evidence in this report is local engineering evidence only.
