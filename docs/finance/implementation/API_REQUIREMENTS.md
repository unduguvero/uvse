# API contracts and backend requirements

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

Endpoint families below are proposed contract surfaces, not existing route claims. Discover actual OpenAPI and reuse equivalent routes; version changes and generate SDK clients. Use stable public IDs, scoped authorization, pagination, consistent typed errors, UTC instants and exact money fields (integer minor units or decimal strings, no float). For write commands require idempotency, actor identity, resource scope, expected version where appropriate; protected actions require transaction challenge. Return transaction reference, status, relevant balances, policy version and next action. No client authority over fees, recipients, authorization or settlement.

| Surface | Read operations | Commands |
|---|---|---|
| Eligibility | effective settings, personal readiness, grace, verification status | branch policy toggle/version, KYC review, pay activation installment |
| Wallet | wallets, balances, lookup, history, limits, destinations | provision, verify destination, challenge, transfer, deposit, withdraw |
| Payments | quote, intent status, receipt | initiate, verified callback, query/reconcile |
| Approvals | requests, inbox, history | submit, approve, reject, request evidence, escalate, cancel |
| Contributions | obligations, installments, split preview, penalties | fund, refund held, waiver, mandate |
| MGR | profiles, rounds, cycles, pot, recipient, strike | propose setup/rule, activate, review candidate, confirm eviction; payout is worker-owned |
| Savings | catalogue, account, restrictions, statement | open, fund, withdraw, lock/term, rollover consent |
| Goals | goals, progress, annual allowance, proposal | create, fund, extend, settle, request exception, collective proposal |
| Programs | catalogue, enrollment, milestones, budgets | propose, publish, apply, consent, approve, milestone review, grant |
| Welfare | fund, progress, receipts | create, fund, request disbursement, close/refund |
| Subscriptions | schedule, obligation, compliance | configure version, fund, escalate |
| Capital | position, residual, share summary | purchase, redemption request, dividend declaration/distribution |
| Investments | catalogue, risk, commitments | consent, commit, fund/exit only when approved |
| Loans | eligibility, products, application, exposure, schedule | apply, consent, approve, disburse, repay, restructure, recover |
| Operations | job status, reconciliation, audit, reports | scoped retry, approve correction, request export |

## Command contracts (illustrative)
Transfer: source wallet ID, recipient ID from scoped lookup, amount minor units, purpose, idempotency key, challenge ID. Server resolves fee and eligibility. Withdrawal quote: amount, verified destination; response fee and total debit, expiry, policy version. Funding: obligation ID, source wallet, amount; response paid/held/allocated/remaining, transaction/receipt references. Approval: request ID, expected version, decision/reason/evidence; server checks independent actor. Worker execution uses internal scoped command, not public endpoint bypass.

## Error semantics
Distinguish invalid input, unauthenticated, unauthorized/not found with privacy, financial eligibility restricted, insufficient available balance, unsupported product/disabled feature, conflict/version/idempotency mismatch, approval required, invalid state, unavailable provider and pending settlement. Preserve existing error envelope. Do not return success if no durable intent or posting exists. Return actionable but non-sensitive blocked reasons. Test all methods against permissions and concurrency; generated SDKs must compile only after API accepted.
