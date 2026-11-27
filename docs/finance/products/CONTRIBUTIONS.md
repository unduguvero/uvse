# Contribution processing

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Rules (D01–D07, L01/L04)
Only MGR linked contributions use 50% member-attributed Branch share capital, 25% CBO savings, 25% isolated MGR cycle pool. Hold each installment; post split atomically upon full individual obligation. All other contributions allocate 100% designated purpose; product-specific immediate for accumulation, full-payment for obligations. Activation fee has independent approved 300/300 destination breakdown, not MGR contribution. Default MGR amount KES 500; executives propose group override confirmed by governance effective next round. Default penalty 100 configurable same process. Full penalty once per overdue obligation including partial payment; penalty to dedicated Group General Funds, not pot. Approved waiver reason and audit. No overpayments.

## Lifecycle
Create policy snapshot and obligation → due → partial/full funding → allocation → receipt. Overdue is orthogonal to funding progress; keep paid/outstanding, penalty assessed/settled/waived and recovery separately. Cancellation, reversal and disputes preserve history. Use deterministic due ordering for collection: overdue first then upcoming deadlines, stable tie-breaker proposed obligation ID; disclose priority. Auto-collection must not collect arbitrary upcoming items before their authorized schedule; evaluate eligible due collection windows.

## Recommended product defaults
Immediate: personal/group/CBO savings and goals, emergency/welfare, projects, voluntary, program savings, direct capital. Completion-based: MGR, enrollment fees, CBO subscription, activation fee; fixed deposits according to funding threshold; investment/special assessments per approved terms. No default production product without documented timing. A group may use a non-MGR obligation without 50/25/25. See partial funding.

## API/worker behavior
Create/list obligations, preview, fund, cancel/refund via governance, assess/waive/pay penalty, mandate management, receipts, collection and delinquency reporting. Generate recurring obligations with unique schedule keys. Jobs use policy snapshots and current authorization. Verify KES 500 → 250/125/125 only when full; partial 300 then 200; direct goal 300 credited immediately; duplicate split/penalty prevented; concurrent funding, cancellation and deadline races; exact rounding and conservation.
