# UVSE Finance and Grow v1.0 readiness report

**As of:** 2026-11-27 · **Decision:** **NO-GO** · **Scope:** API/backend P0–P9 only

This report records the completed P0 source audit, local P1 backend foundation and first P2 B04 member-transfer slice against the complete Finance v1.0 package. It does not authorize real-money service, production deployment, live provider credentials, customer-fund custody, frontend integration or release. All 97 approved decisions remain intact in the decision register and traceability matrix.

## Source baseline

| Repository | Branch | Local HEAD | Checkout note |
|---|---|---|---|
| `uvse-api` | `main` | `a26ea19f8e13ff9c5639b90f9f6d55f052a0c2e4` | Clean at audit start; local `origin/main` matched |
| `uvse` | `main` | `fa1270f9e8d5424c549f3f1b6f1c59f44a2a22a0` | User-provided `docs/finance/` was untracked and preserved |

Other five UVSE repositories were read-only audited for local instructions and state; all were on `main` and clean at the listed SHAs in [P0_REPOSITORY_AUDIT_AND_GAP_ANALYSIS.md](P0_REPOSITORY_AUDIT_AND_GAP_ANALYSIS.md). No remote fetch was run; remote tracking refs may be stale.

The P1 durable-job and schedule work is committed locally as `uvse-api` feature commits `1a60f44` and `0689420`; Foundation general-wallet support is committed as `582a375`; the P2 B04 member-initiated same-Foundation transfer slice is committed as `8c989d6` on `codex/uvse-finance-v1-p1`, in the external worktree `/home/mianni/.local/state/codex-worktrees/uvse-api-finance-v1`. These commits are not part of the canonical `uvse-api` checkout or remote `main`. The P0 repository-head table remains the audit baseline.

## Phase readiness

| Phase | Status | Evidence / exit condition |
|---|---|---|
| P0 — repository audit and gap analysis | Complete | Full finance package and repository instructions reviewed; all 97 approved IDs appear exactly once in the trace matrix with requirement source, current implementation/test evidence and explicit gaps/conflicts. Readiness renderer/docs checks passed; release remains NO-GO. |
| P1 — ledger, policy, authorization and worker foundation | In progress | Added a reference-only durable job table, fenced worker envelope and persisted fixed-interval schedule cursor (`1a60f44`, `0689420`), Foundation-owned general-wallet provisioning (`582a375`), an immutable, audited Branch-scoped eligibility policy foundation (`188eeb3`), read-only durable queue/schedule metrics (`191a871`), and a fenced database-only executor that atomically commits handler effects, audit, outbox and job completion (`29590e6`). The combined finance eligibility, ledger, migration, ownership and registry modules passed 57 PostgreSQL tests; the combined durable-job, effect and monitoring tests passed 22 focused PostgreSQL tests, and static/architecture checks pass. Product handler registration, worker deployment, approved alert thresholds/controls, product-specific accounts, notice delivery, member snapshots and restriction enforcement remain. |
| P2 — wallet/provider | In progress | The approved default withdrawal fee is verified. Commit `8c989d6` adds same-Foundation member-initiated transfers by exact lookup, direct and split quote, request/posting revalidation, and cross-Foundation denial; `tests/test_signup_http.py` passed 59 PostgreSQL HTTP tests. B04 remains partial because operation restrictions and organization-source cross-scope eligibility remain open. Verified destinations, configurable limits, provider-cost accounting, provider reconciliation and governed internal-transfer disputes/reversals also remain open. |
| P3 — requirements/community/contributions | Not started | Current contributions do not implement the approved 50/25/25 MGR posting, requirement/grace gate or penalty/recovery accounts. |
| P4 — MGR | Not started | Current path is approval-gated and caller-ordered; approved random order, automatic payout and recipient’s personal obligation check are absent. |
| P5 — savings/goals | Not started | Goal-shaped programs exist; savings/fixed deposits and shared yearly goal quota are absent. |
| P6 — programs/welfare/subscriptions | Not started | Current proposal flow is partial; welfare is explicitly rejected and CBO subscriptions/milestone grants are absent. |
| P7 — capital/investment | Not started | No share-capital or investment domains found; keep real-money features disabled. |
| P8 — lending/guarantees | Not started | No loan/guarantee domain found; keep lending disabled. |
| P9 — backend closeout | Not started | Requires migrations, disposable PostgreSQL, API E2E, concurrency/security/integrity, provider sandbox and worker recovery evidence. |
| P10+ — frontend/device | Deferred by instruction | No web/mobile integration, authenticated browser or physical Android E2E before P0–P9 backend acceptance. |

## Verification status

- P0 focused unit baseline: `uv run pytest -q tests/test_finance_money.py tests/test_finance_policies.py tests/test_finance_transfer_allocation.py tests/test_contributions_domain.py tests/test_payment_providers.py` — **61 passed** at audit baseline `a26ea19f8e13ff9c5639b90f9f6d55f052a0c2e4`.
- P1 PostgreSQL/migration checks: `uv run pytest -q tests/test_durable_jobs.py tests/test_database_runtime_registry.py tests/test_foundation_migrations.py::test_fresh_owned_migrations_match_metadata` — **18 passed** on `0689420`, using a fresh, no-volume PostgreSQL 17 container bound only to `127.0.0.1:32768` and `uvse_foundation_test`. Coverage includes competing workers/schedulers, expired/stale leases, heartbeat/fencing, idempotency, transaction rollback, bounded catch-up/pause-resume, backoff, dead-letter and migration downgrade/re-upgrade/history retention.
- P1 static/architecture checks passed: `uv run ruff check .`, `uv run ruff format --check .` (422 files), `uv run mypy src/` (227 source files), `uv run pyright` (0 errors/warnings/informationals), `uv run python scripts/check_architecture.py`, and `git diff --check`.
- Foundation wallet verification on `582a375`: `uv run pytest -q tests/test_finance_ledger.py tests/test_foundation_migrations.py` — **40 passed**. This covers root Foundation wallet provisioning and idempotency, owner separation, refusal to downgrade while a Foundation wallet exists, migration-head preservation, the ledger invariants and migration history checks.
- Eligibility foundation verification on `188eeb3`: `uv run pytest -q tests/test_finance_eligibility_policy.py tests/test_finance_ledger.py tests/test_foundation_migrations.py tests/test_database_ownership.py tests/test_database_runtime_registry.py` — **57 passed**. This verifies scope, independent toggles, audited versions, scheduled grace, concurrent version creation, immutable policy history, migration ownership and Alembic metadata drift. It does not exercise notice delivery or restrictions.
- Durable-worker monitoring verification on `191a871`: `uv run pytest -q tests/test_worker_monitoring.py tests/test_contribution_cycle_reminders.py::test_worker_monitor_reports_due_cycle_reminder_rows` — **3 passed** against the guarded disposable PostgreSQL database. Snapshot output is aggregate-only and the existing CLI labels its health scope as legacy contribution/email workers; durable job metrics do not set queue health or add thresholds. Ruff, format, mypy (228 source files), pyright (0 diagnostics), architecture boundaries and `git diff --check` passed.
- Durable handler execution verification on `29590e6`: `uv run pytest -q tests/test_durable_jobs.py tests/test_durable_job_execution.py tests/test_worker_monitoring.py tests/test_contribution_cycle_reminders.py::test_worker_monitor_reports_due_cycle_reminder_rows` — **22 passed** on the same disposable PostgreSQL service. The tests cover stale fencing before handlers, lease expiry during a handler, savepoint rollback when the caller catches a handler failure, and atomic ledger/audit/outbox/result/completion commit. Ruff, format (428 files), mypy (228 source files), pyright (0 diagnostics), architecture boundaries and `git diff --check` passed.
- P2 B04 member-transfer verification on `8c989d6`: `uv run pytest -q tests/test_signup_http.py` — **59 passed** on a fresh PostgreSQL 17 test container with `/var/lib/postgresql/data` mounted as tmpfs at `127.0.0.1:32769`; the container was removed after the run. The existing Finance container was found to have a named data volume and was left untouched. The test covers CBO-scoped browsing, exact same-Foundation recipient/CBO wallet lookup, member-source direct and split transfers through posting, ledger balances, and denial/no disclosure outside the Foundation. Ruff, format on the changed files, mypy (228 source files), pyright (0 diagnostics), architecture boundaries and `git diff --check` passed. Code Review Graph reports this HTTP-to-handler flow as statically unlinked; endpoint PostgreSQL tests provide direct coverage.
- The API CI job requires PostgreSQL 17 and the complete `uv run pytest -q` suite. Local PostgreSQL tests used the guarded disposable `uvse_foundation_test` on the workspace-approved loopback port with explicit confirmation. The persistent `uvse_e2e` database was not accessed.
- No application build, browser/device E2E, provider call, live settlement or production deployment was performed.

## Blocking gaps and policy constraints

1. Complete P1 policy/ledger/eligibility foundations and implement the financial restriction state machine, existing-obligation servicing, requirement grace/notice and explicit activation-fee exception before enforcing outgoing restrictions.
2. Reconcile the existing MGR escrow path with the approved split: 50% member-attributed Branch share capital, 25% CBO savings and 25% isolated MGR cycle pot, posted only after each member’s full obligation is funded.
3. Replace caller-ordered recipients with an immutable, auditable unbiased permutation; implement automatic payout only after pot, eligibility, ledger and recipient-obligation checks.
4. Preserve L03. The approved docs leave open whether authorized fallback/guarantee funding satisfies the recipient’s “personally satisfy” condition. Do not bypass this check or enable that edge until the interpretation is explicitly settled.
5. Extend the P1 job/schedule primitive with worker monitoring, operational controls and product-handler integration; then add authorized collection/recovery/penalties/strikes, savings/goals, programs/welfare/subscriptions, shares/investments and loans/guarantees as sequenced in the backlog.
6. No unapproved production limits, interest, loan pricing/tenor, matching budget, custody provider, legal terms or grace duration may be invented. Sandbox defaults must be explicitly synthetic and isolated.

## Release stance

Finance remains **NO-GO**. Sandbox code and unit tests do not establish custody, provider settlement, compliance, durable operations, customer-fund recovery, device acceptance or production authorization. The phase gate can advance only with evidence recorded in [DECISION_TRACEABILITY_MATRIX.md](DECISION_TRACEABILITY_MATRIX.md) and the structured workspace readiness ledger.
