# Backend-first acceptance criteria

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

All 97 decision IDs must map to implemented policy/service, API/worker, automated test and evidence or explicitly tracked gap. No blanket pass on code presence. The following minimum gates are in addition to individual decision traceability.

| ID | Backend acceptance criterion | Decision links |
|---|---|---|
| BE01 | Balanced immutable journal, exact money, atomic projection, idempotent replay and concurrent spend protection | B07,K03,K05 |
| BE02 | Five operational owner types and system accounts, scoped search/transfer, no cross-foundation leakage | B03,B04,K08 |
| BE03 | Branch flags off, grace notified, A/L restricted matrix enforced in API and workers; activation fee partial and 300/300 | A01–A06,L05,L10–L12 |
| BE04 | Deposit only verified; withdrawal fee 0 through 200, 2% above, on top; verified destinations; platform fee accounting | B01,B02,B05,B06,K01–K03 |
| BE05 | Equal executive rights; independent approval, source policy, holds, TTL, release and recheck | C01–C07 |
| BE06 | Correct MGR hold/full split; non-MGR product-specific 100%; no overpay; refund original wallet | D01–D04 |
| BE07 | Group defaults/customization, full penalty once after deadline, waiver, separate Group General Funds | D05–D07,F02,L04 |
| BE08 | MGR 2+ eligible, one active rotation, weekly/monthly, random new order, next-round changes, governed exit | E01–E04,E06,E08 |
| BE09 | Isolated pots, 100% and recipient obligation, immediate one-time payout, independent next cycle | E05,E07,L02,L03 |
| BE10 | Auto-collect six hours, partial, deterministic priority, mandate and deadline validation, cascade | F01–F05,L01 |
| BE11 | 3 strikes, reset policy, group+CBO confirmation, future MGR only, preserve entitlements | F05–F09 |
| BE12 | Savings/goal immediate funding, limits across goals/calendar, completed exemption, exceptional closure, approved collective proposal | G01–G06,L06,L07 |
| BE13 | Maturity wallet/explicit rollover, early exit terms, independent interest flags | G07–G09,L08 |
| BE14 | Program publish/enrollment/terms, budget, milestone matching disabled until approved, excess and welfare governed | G10,H01–H06 |
| BE15 | CBO subscription 3000/4 months versioned, partial/overdue no freeze | H07,H08 |
| BE16 | Capital ownership, 500/share, direct funding, governed redemption/dividends, transfer disabled | I01–I05,L12 |
| BE17 | Investment catalogue, approved terms/provider, real-money disabled | I06,I07 |
| BE18 | Loan domain, secured 3x/4x, one active loan/guarantee, CBO approval, pricing gates, recovery | J01–J08,L08,L12 |
| BE19 | Durable jobs, restarts, concurrent workers, retries, missed schedule and effect/outbox atomicity | E05,E07,F01,K03,K04 |
| BE20 | Reconciliation, audit, role privacy, exit/succession, membership asset preservation | B07,K03–K08,L09 |
| BE21 | Sandbox default, mandatory compliance independent, authorized custody and explicit live gates | K01,K02 |

Backend gates: lint/format/types, migration head and fresh/upgrade test, unit, PostgreSQL integration, contract tests, API E2E, worker concurrency/crash/replay, reconciliation and security. All critical failures block backend acceptance. Record exact commands, branch/SHA, environment, test counts and artifacts, not fabricated results. Frontend gates after API freeze: generated clients, shared UI integration, web/mobile tests, then authenticated browser and physical Android E2E last. Production requires separate approval.
