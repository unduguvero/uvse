# API-first implementation roadmap

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Strategy and gate order
Do not begin UI implementation or physical-device acceptance as a condition of backend completion. Backend API E2E (HTTP/service/database/worker/provider sandbox) is part of early verification; device and authenticated browser E2E are final. Audit first, then implement missing or conflicting features in dependency order, preserve working functionality, use focused PRs and evidence. This roadmap supersedes earlier priority order where inconsistent, not repository branch governance.

| Phase | Deliverables | Exit gate |
|---|---|---|
| P0 discovery | read-only inventory of all seven repos, existing docs, OpenAPI, DB/worker infrastructure, test baseline; map 97 decisions | gap matrix, actual SHAs, commands, blockers, no speculative code status |
| P1 foundation | ledger, exact money, ownership/scope, security/challenges, eligibility, policy versions, audit, durable job/outbox primitives | PostgreSQL invariants, migrations, isolation, replay and worker crash tests |
| P2 wallet | deposit/transfer/withdrawal, fee, holds, provider sandbox, approvals, reconciliation | API E2E verified provider and authorization; concurrency and ambiguous payout |
| P3 community/contributions | executive authority, group/CBO wallets, obligations, partial funding, allocation, penalties, mandates | 50/25/25 exclusive, 100% others, refunds, policy snapshots |
| P4 MGR | profile/round/cycle, random order, scheduler, automatic payout, collection, recovery, strikes/eviction | multi-cycle worker E2E with missed schedules/replay, separate pools and governance |
| P5 savings/goals | entity accounts, locks, maturity, quota, collective proposals | annual quota concurrency, restriction/rollover, disbursement approval |
| P6 programs/welfare/subscriptions | enrolment, funding, milestones, grants disabled, welfare, CBO recurring jobs | budget/contribution/reconciliation checks and gate tests |
| P7 capital/investment | member shares, direct purchase, redemption/dividends, catalogue | residual/aggregate accuracy; feature activation tests |
| P8 lending | secured member loans, guarantee, schedules, repayment, recovery; disabled live | eligibility, collateral race, approval, worker recovery; no live product |
| P9 backend closeout | integration of all workers and APIs, observability, reports, security, readiness evidence | full suite, migration, API E2E, crash/replay, no critical gaps; contract baseline |
| P10 frontend | generated contracts, uvse-web/uvse-mobile integration, nativekit/surfacekit/tokens as needed | UI component/unit/contract tests and builds |
| P11 final acceptance | authenticated browser and physical Android E2E, role and accessibility checks | screenshot/evidence, defects fixed, independent release review |
| P12 production | approved custody/provider, compliance, numerical schedules, backups, monitoring, security | explicit live authorization, controlled rollout and rollback plan |

P1–P9 are current priority. Code/test all finance/community/contributions/MGR and dependent domains before P10/P11. Parallelize independent backend tasks only where schema/domain boundaries clear. Do not defer security, audit, notifications or worker testing. Track hosted CI billing/access if blocked; run local equivalent checks, do not label hosted CI passed. Physical device acceptance deferred, not waived. Use fresh disposable PostgreSQL and synthetic seed; do not write to existing reusable Greek/other E2E databases without explicit authorization. No production deployment, live provider, real funds, secret retrieval or destructive DB changes authorized by this package.
