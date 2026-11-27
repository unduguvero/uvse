# Feature activation matrix

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

| Capability | Implementation expectation | Default |
|---|---|---|
| Wallet / deposits / transfers / withdrawals | complete sandbox lifecycle | sandbox, scoped and restricted |
| Activation fee / KYC gate | independent branch configuration, tests | off |
| Contribution / MGR | full lifecycle, jobs and audit | sandbox, group activation and mandates |
| Savings / goals | flexible and collective products | sandbox |
| Savings interest / fixed deposit interest / loan interest | independent product controls | off until approved terms |
| Programs / emergency funds | publish and governed enrollment | approved publication/fund policy |
| Matching | milestone-based mechanism | off until approved funded program |
| CBO subscription | recurring worker | default 3000 per four months |
| Capital / direct purchase | attribution and reports | sandbox |
| Share redemption / dividends | governed execution | approved capital rules/declaration |
| Share transfers | capability gated | off pending legal/ownership rules |
| Investment catalogue | discover / eligibility / risk terms | catalogue only; real-money off |
| Loans / guarantees | domain and journeys | lending off pending terms/readiness; group/CBO later |
| Live provider settlement | adapter and reconciliation | off pending readiness |

Flags must be server-enforced, scoped, auditable and fail closed where necessary. Feature presence never implies authorization. Sandbox fixtures cannot be confused with real money. Do not use UI-only flags. Test default, authorized enablement, unauthorized enablement, shutdown and existing commitment settlement.
