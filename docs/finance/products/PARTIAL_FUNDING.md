# Partial funding and obligation settlement

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

An obligation records product, owner, beneficiary, expected/paid/outstanding, policy version, due date, eligible funding sources and allocation timing. Every funding installment has its own idempotency key, receipt and original wallet reference. No overpayment; excess stays in wallet. Lock obligation and funding account; reject or cap requested amount transparently according to API contract (do not silently debit a different amount). Distinguish paid, held, allocated and remaining. Full funding is a state transition exactly once.

Completion-based: fund into obligation-specific held balance; only at full funding execute allocation atomically. Legitimate cancellation refunds held amounts to their original wallet via compensating entries. Immediate: credit designated product per installment; cancellation of already allocated funds follows product refund rules, not a generic hold release. Do not refund twice. Use audit, receipts, reversal references and scope checks. Partial funding cannot be used to bypass spend restrictions. Existing obligations and activation fee can be paid by restricted member under explicit eligibility exception.

Verify split failure leaves consistent hold state; concurrent installments cannot overfund; duplicate payment cannot increase totals; cancellation vs final installment races resolve deterministically; refunds are attributed to original payer; partial penalty settlement handled separately. See contributions and product definitions.
