# Financial ledger

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Requirements
A single authoritative double-entry ledger serves all products. Use exact integer minor units or exact Decimal, consistent with existing API storage. KES only for initial operations. A journal contains immutable balanced entries, currency, posting time, reference, semantic operation, policy version, actor/service identity and correlation ID. No direct balance mutation; projections are derived and reconciled. A balance cannot go negative unless explicitly authorized by a credit facility (none implied here). Pending provider money is not spendable. Holds, pending, restricted and encumbered amounts must be distinguishable and not double-counted. Prefer a transactional subledger for holds and asset restrictions, or explicit hold accounts consistent with existing architecture.

## Posting contract
Validate tenant, resource ownership, policy, authorization, amount, available balance, idempotency and state transition. Lock all affected accounts/obligations in deterministic order or use equivalent serializable retry. In one transaction insert journal and entries, update related product state and projections, store result/idempotency and outbox event. Assert balanced debits/credits, unique posting reference and nonnegative available funds. Roll back entire unit on failure. Reversals reference original journal, preserve history and require authorized process; prohibit duplicate or excessive reversal.

## Accounting design examples (illustrative, finalize chart of accounts locally)
| Event | Debit / credit economic movement |
|---|---|
| Verified deposit | provider clearing asset increases; member wallet liability increases |
| Internal transfer | sender wallet liability decreases; recipient liability increases |
| Withdrawal settlement | wallet liability decreases by amount+fee; settlement asset/payable adjusted by payout; fee income recognized separately under approved accounting |
| Held installment | wallet available decreases; obligation reserve/held increases; no destination credit yet |
| MGR split | obligation reserve decreases; member-attributed capital, CBO savings and isolated cycle pool credited atomically |
| MGR payout | pool decreases; recipient wallet liability increases |
| Savings funding/maturity | move liability between wallet and savings product; interest separate approved posting |
| Approved refund | release or reverse held funding back to original source |

Exact account classifications for shares, pooled liabilities, custody and income require approved chart of accounts and legal review. Avoid assuming equity treatment without authorization.

## Verification
Conservation per journal and currency; replay returns same result; failed split no partial credits; simultaneous requests cannot overspend; independent recomputation from entries matches projections; no tenant leakage; rounding remainder deterministic; provider pending not credited; reversal cannot exceed original. Test concurrent PostgreSQL transactions rather than relying on SQLite semantics. See [integrity](TRANSACTION_INTEGRITY.md), [tests](../implementation/TEST_SCENARIOS.md).
