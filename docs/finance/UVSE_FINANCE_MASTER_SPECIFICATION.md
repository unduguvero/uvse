# Master finance and Grow specification

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Goal and scope
UVSE is a community financial operating system connecting Finance (wallets/payments), Grow (programs, goals, savings, rotations, investments), Community (membership, collective contributions, governance) and Trust (security, ledger, audit). Platform → Foundation → Undugu Branch → CBO → Group → Member. Backend is the authoritative source for ownership, authorization, money, terms and state. All 97 decisions are approved, not evidence of implementation.

## Non-negotiable delivery strategy
API/backend and durable workers first. Audit existing uvse-api domains, Alembic, PostgreSQL, tests, jobs, policies, OpenAPI and legacy references before editing. Reuse working components. Build and test finance engines and workers on disposable databases, including automated API E2E and restart/concurrency tests. Web/mobile integration follows backend contract acceptance. Physical Android and browser UI E2E are final acceptance activities, not prerequisites for core code. No live money, production data or provider credentials without explicit approval.

## Functional scope
| Capability | Functional responsibility | Detail |
|---|---|---|
| Ledger / trust | Double entry, immutable postings, traceability, reversals | [Ledger](foundations/FINANCIAL_LEDGER.md) |
| Wallets | Accounts, balances, verified deposits/withdrawals, transfers, fee policies | [Wallets](products/WALLETS_AND_PAYMENTS.md) |
| Eligibility | Optional branch gates, grace, exceptions | [Eligibility](foundations/FINANCIAL_ELIGIBILITY.md) |
| Contribution | Obligations, installments, product allocation, penalties | [Contributions](products/CONTRIBUTIONS.md) |
| MGR | Rounds/cycles/random recipients, pot, payout, discipline | [MGR](products/MERRY_GO_ROUND.md) |
| Savings | Entity-aware accounts, locks, maturity, restrictions | [Savings](products/SAVINGS_AND_DEPOSITS.md) |
| Goals | Target funding, limits and collective proposals | [Goals](products/GOALS.md) |
| Programs | Catalogue, enrollment, milestones, matching | [Programs](products/PROGRAMS.md) |
| Welfare | Ring-fenced funds, eligible beneficiary | [Welfare](products/EMERGENCY_AND_WELFARE_FUNDS.md) |
| Subscription | Recurring CBO obligation | [Subscriptions](products/CBO_SUBSCRIPTIONS.md) |
| Capital | Member attribution, unit/residual, dividends/redemption | [Shares](products/SHARE_CAPITAL.md) |
| Investments | Catalogue, commitments, risk and disabled real-money | [Investments](products/INVESTMENTS.md) |
| Credit | Secured lending, guarantees, recovery | [Loans](products/LOANS_AND_GUARANTEES.md) |
| Operations | Workers, outbox, reconciliation, reports | [Workers](operations/DURABLE_WORKERS.md) |

## Operating principles
Exact money, no client-side authority, balanced atomic journals, scoped resource authorization, independently approved value movement, idempotent retries, explicit balance restrictions, no silent deductions, informed mandates, privacy, product versioning, no destructive history edits, no real-money claims without authorization. Receipts and views must derive from committed records. Avoid duplicate financial balances when reporting group/branch aggregates. Financial services support accessible partial funding and sustainable growth rather than debt pressure.

## Success criteria
A fresh sandbox database can provision multiple isolated foundations and branches, members and organizational wallets; exercise deposits, transfers, approvals and restrictions; generate MGR obligations, hold installments, split fully funded contributions, collect overdue funds, handle strikes and automatically release eligible payouts; verify savings, goals, program funding, shares, subscription and credit lifecycle; reconcile provider fixtures; survive worker failure/replay; produce accurate reports and immutable audit trails. Disabled features tested for both allowed sandbox lifecycle and denied unauthorized activation. Frontend later consumes the same verified contracts, with no alternate money implementation.
