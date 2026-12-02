# Financial state machines

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

States below are proposed names. Map to actual enums; transitions guarded by authoritative command and recorded event. Do not conflate job state, money settlement and product lifecycle.

| Aggregate | Normal transitions | Exceptions / invariants |
|---|---|---|
| Deposit | created → submitted → pending → verified → posted | failed only definitive; ambiguous → reconcile; no credit before verification |
| Withdrawal | quoted → requested → reserved → approved(if required) → submitted → pending → settled | denied/cancelled/expired release before payout; ambiguous retains hold; verified failure releases |
| Transfer | requested → reserved(if approval) → approved → posted | atomic journal; reversal separate |
| Approval | pending → needs_information/approved/rejected/expired/cancelled → executed | independent actors; version changes invalidate; reserve release |
| Obligation | scheduled → due → partial → fully_funded → allocated | overdue orthogonal; cancellation/refund/reversal separate; no overfund |
| MGR round | draft → active → completing → closed | participant snapshot/order immutable; unresolved commitments settled governed |
| MGR cycle | scheduled → open → funded → payout_eligible → paid → closed | deadline/delinquency orthogonal; pot isolated; payout once |
| Savings | active → restricted/locked → maturity eligible → matured/rolled_over → closed | product restrictions orthogonal; wallet credit once |
| Goal | active → target_reached → settled/extended/continued | annual allowance, exceptional closure; completed settlement exempt |
| Program | draft → published → active → completed/closed | enrollment separate; funding restricted; suspension/withdrawal governed |
| Welfare | open → funding → approved disbursement(s) → closed | partial allowed per terms; excess governed |
| Subscription | scheduled → due → partial → satisfied | overdue and escalation no freeze |
| Share redemption | requested → approved → settled | restricted assets or new request gate; reversal separate |
| Loan | draft → applied → consent_pending → approved → disbursed → active → repaid/closed | arrears/default/restructure; recovery and release governed |
| Guarantee | requested → consented → encumbered → released | decline/expiry, partial recovery; no double pledge |
| Job | scheduled → claimed → running → completed | retry_wait/dead_letter; lease recovery; effect unique business key |

For each transition document command, preconditions, locking, journal/hold effects, audit, outbox and replay behavior. Explicitly test illegal transitions, races and stale policy. Current financial eligibility may block new commands while allowing existing commitments to settle.
