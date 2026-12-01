# Financial test scenarios and verification plan

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

Use deterministic synthetic identities, multiple foundations/branches/CBOs, 1-member and 2+ groups, executives and independent approvers, scoped service actors, injected clock, fake provider, PostgreSQL. No real funds, no personal KYC data. Exercise fresh isolated DB and migration upgrade fixture; do not reset existing reusable DB without authorization.

| ID | Scenario | Expected result |
| --- | --- | --- |
| T01 | Concurrent spends exceed available balance | exactly eligible transactions post; balanced journal, no negative |
| T02 | Same key replay after lost HTTP response | original response; one posting |
| T03 | Same key different payload | conflict, no effect |
| T04 | KES 200 vs 201 vs 1000 withdrawal | fee 0, 2% full amount per exact approved rounding, 20; 1000 debits 1020 |
| T05 | Deposit callback duplicated, invalid signature or amount mismatch | one valid posting; invalid/mismatch exception |
| T06 | Provider timeout after payout submission | pending hold; query/reconcile, no second payout |
| T07 | Definite failed payout | release amount+fee hold; no settled debit |
| T08 | Cross-foundation recipient / forged scope | denied, no private details |
| T09 | Two flags off/on combinations and grace boundary | allowed/restricted matrix per policy |
| T10 | Restricted wallet receives funds / ordinary send / external withdraw | inbound allowed; outgoing denied |
| T11 | Restricted member pays activation 300+300 | allowed, only fully funded satisfies, 300/300 split; no referral |
| T12 | Restricted existing loan/obligation/payout/redemption vs new request | existing settlement allowed, new blocked |
| T13 | Dual role and branch delegated KYC | correct member rules and reviewer scope |
| T14 | Three executives request, same person approves as other role | all can initiate; self-approval denied/escalated |
| T15 | Approval expires at 72h, rejected/cancelled | reservation released once, cannot execute stale |
| T16 | Approve then change destination/amount or revoke approver | reauthorization required, no unsafe execution |
| T17 | KES 500 MGR obligation 300 then 200 | first held, second atomic 250/125/125 allocation |
| T18 | Non-MGR goal 300 and enrollment installment 300 | goal immediately credited, enrollment held until full |
| T19 | Concurrent final installments and cancellation | no overpay; consistent allocation or refund |
| T20 | Odd minor-unit MGR split | deterministic remainder per approved rule, balanced |
| T21 | One group member / two active participants / multiple rotations | group allowed; MGR min 2; one active per member |
| T22 | Random sequence twice / new round | immutable sequence per round, permutation of eligible set; fresh draw next |
| T23 | Pot incomplete or recipient obligation unsatisfied | payout denied |
| T24 | Pot complete early, payout worker duplicate | immediate automatic payout exactly once |
| T25 | Prior payout blocked, next scheduled cycle | separate pot and obligations open on time |
| T26 | Group amount/penalty change during round | old snapshot retained, next round new values |
| T27 | 6h collection with insufficient balance and multiple due obligations | available partial; overdue then deadline stable order |
| T28 | Partially paid at deadline; repeated job | full penalty once to Group General Funds |
| T29 | Fallback with invalid mandate/locked/encumbered assets | skip unauthorized recovery, review; no duplicate pledge |
| T30 | Multiple fallback deductions same cycle | one strike; three cycles candidate |
| T31 | Candidate without CBO confirmation or review pending at rollover | no eviction; pending review strike preserved |
| T32 | Confirm eviction / participant exit / below two | future MGR only; rights preserved; governed settlement then deactivate |
| T33 | Three goal withdrawals across goals, fourth, completed full settlement | fourth denied unless exception; full completed settlement exempt |
| T34 | Two simultaneous final quota withdrawals | no quota bypass |
| T35 | Collective goal disbursement without proposal or approval | denied; both required |
| T36 | Fixed deposit maturity duplicated / rollover consent | credit once or explicit rollover; restricted wallet inbound allowed |
| T37 | Interest flags and early exit | independent product controls; approved terms/charge required |
| T38 | Program enrollment, restricted member, matching disabled | nonfinancial allowed; new commitment denied; no unapproved matching |
| T39 | Approved milestone repeated or budget exhausted | one disbursement, no overspend |
| T40 | Welfare partial disbursement and unused funds | policy+approval, disclosed refund/reallocation |
| T41 | CBO subscription four-month schedule and duplicate generator | one 3000 obligation by default; overdue not freeze |
| T42 | Capital 750, direct/MGR aggregate scopes | one share, 250 residual; scoped totals, per-member whole-unit floor, no double count, ledger mismatch fails closed (focused API tests pass) |
| T43 | Redemption encumbered / dividend replay / transfer disabled | denied or one authorized distribution |
| T44 | Live investment or lending before approval | blocked server and worker |
| T45 | Loan 3x/4x, multiple active attempts and guarantee | policy limit, one active baseline, fully secured; pure policy, scoped draft/catalogue APIs and PostgreSQL application tests verify 3x/4x gating, direct-CBO and Group-member scope, membership/restriction/MFA checks, idempotency, exact policy-version snapshot and one-active-loan database enforcement, including a concurrent loan-insert race. Guarantee, collateral reservation and concurrent application/guarantee races remain open |
| T46 | Loan default recovery and guarantee release | pure allocator verifies borrower-first recovery, proportional guarantor limits, deterministic rounding and retained shortfall; ledger posting, collateral release and worker paths remain open |
| T47 | Worker crash before commit / after commit before ack | rollback or same effect on replay; no duplicate |
| T48 | Expired lease and second worker / missed schedule | fence stale worker, repair without lost or duplicate obligation |
| T49 | Outbox failure / duplicate delivery | financial commit preserved, notification dedup |
| T50 | Provider reconciliation discrepancy and correction | case evidence, independent approved reversal, audit |
| T51 | Membership change/permanent exit/succession | share-capital history remains owner-readable after both Branch memberships end without auto-settlement (focused test passes); collective settlement, exit and succession remain open |
| T52 | Report scope/aggregation and historical policy | own/scoped visibility, totals reconcile, historical snapshot preserved |
| T53 | Fresh migration + upgrade from synthetic previous baseline | correct head and no unintended destructive changes; migration `0086_loan_applications` is also tested through empty downgrade/re-upgrade and metadata drift |
| T54 | Logs/receipts/callbacks/security challenges | no secrets, replay denied, audit correlation |
| T55 | Loan term omissions, restricted/member gates and guarantor scope | activation and application fail closed; default 3x and explicitly approved 4x only. P8 has versioned disabled product drafts and member catalogue, plus nonbinding member application drafts bound to exact enabled terms. Guarantee approval, collateral reservations and loan lifecycle remain absent |

Expand into parameterized unit/property tests, PostgreSQL concurrency tests, API contract/E2E and durable-worker integration. Record fixtures, clock, expected postings and invariant assertions. Critical paths must test both denied and accepted scenarios. No test count assumed. Use existing repository commands; run targeted tests during implementation and complete suites before backend closeout.
