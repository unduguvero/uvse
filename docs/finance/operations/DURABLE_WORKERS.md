# Durable financial workers — API-first execution contract

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Runtime design (proposed, adapt to existing infrastructure)
Use existing durable job/outbox implementation if adequate; otherwise use PostgreSQL-backed durable jobs with transactional enqueue, stable business key, job type, payload schema version, tenant/scope, scheduled_at, priority, state, attempts, next_attempt_at, lease owner/expiry, heartbeat, correlation, last sanitized error and result reference. Claim safely (e.g. SKIP LOCKED), use bounded leases and fencing/version checks, retry transient failures with bounded backoff, dead-letter permanent/repeated failures. No in-memory-only schedule or process-local locks. Separate scheduler, job executor and notification delivery logically; multiple worker replicas safe. Persist schedule cursor and backfill missed jobs; never silently skip deadlines. Use stable keys so replay/requeue cannot repeat money movement. Do not hold DB transaction open across provider network calls. Service actor least privilege; kill switches and live mode checks at execution.

| Job | Trigger / unique business key | Required behavior |
|---|---|---|
| Cycle open | profile/round/cycle scheduled time | snapshot obligations and isolated pot once; previous pending doesn't block |
| Obligation generate | product/owner/period | create once, versioned policy |
| Reminder | obligation/notice type/recipient | notify before deadline; delivery independent |
| Auto-collect | obligation/authorized collection window | 6h predeadline; overdue priority then due date; partial funds |
| Late penalty | obligation | after deadline if unpaid, full penalty once |
| Fallback | obligation/source/authorized attempt | notice and mandate; cascade; stop at outstanding |
| Strike | member/cycle | one incident, candidate at 3; no automatic eviction |
| MGR payout | cycle | triggered on full funding + scheduled repair scan; 100% and recipient own obligation; atomic once |
| Round rollover | profile/round | settlement/rule snapshots/new random sequence/reset eligible strikes |
| Approval expiry | request | expire default 72h, release hold atomically |
| Activation grace | branch/policy/member | notice effective date and evaluate restriction; no destructive balance change |
| Subscription | CBO/period | four-month default, partial and overdue reminders |
| Savings / goal funding | mandate/occurrence | allowed amount and consent; no new commitment when restricted |
| Deposit maturity | account/term | wallet credit or explicit rollover exactly once |
| Loan repayment | loan/installment/window | authorized payment; existing obligations allowed |
| Loan recovery | loan/default action | borrower then guarantors; approval/consent restrictions |
| Program milestone | program/enrollment/milestone | verified expenditure, approved grant, budget reservation |
| Provider status | external intent/attempt | query ambiguous settlement, never new payout blindly |
| Reconciliation | provider/window/cursor | match, exception and independent correction |
| Outbox delivery | event/recipient/channel | at least once with dedup |
| Report/export | request/snapshot | scoped result, retry, expiry |

## Transaction boundaries and ordering
Job claim transaction separate from effect transaction. Effects atomically commit journal, product state, unique business key and outbox; then acknowledge job. Crash after effect before acknowledgement returns existing result on replay. Enqueue payout on full funding in same transaction as split; repair scanner detects eligible unpaid cycles. Per-account locking + deterministic eligible obligation selection prevents overspend and priority races. Deadline checks evaluate actual authoritative business time, not mere scheduler delay. No auto-collection before authorized window, no penalty before deadline, no fallback without notice/mandate. Distinguish job state from financial status. External I/O uses intent/verification protocol; retries query ambiguous settlement.

## Observability / operations
Worker health/heartbeat, queue depth by type, oldest due age, scheduling lag, retry/dead-letter counts, stale leases, ambiguous provider attempts, reconciliation discrepancy, job execution audit. Operator list/detail, pause/resume scoped job type, authorized retry/replay, reason/evidence, dry-run where safe. No manual arbitrary posting or force-settlement. Readiness endpoints/report show failures and evidence. Retention policy for payloads/logs. Restart and graceful shutdown tests, clock injection, fake provider, multiple workers, lease expiry, duplicate events, missed schedules, crash before/after commit and after external request. Test zero duplicate money and no lost obligations.
