# Financial policy register

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Authority and precedence
Approved decisions in the decision register and the baseline below override conflicting legacy UCFMS/undugufcms documents. The documents in this package are requirements, not verification of current code. Proposed implementation details must not be promoted to business policy without approval. No referral commission.

| Policy | Approved baseline | Scope / change authority |
|---|---|---|
| Currency | KES | platform |
| Default external provider | M-Pesa; provider abstraction | authorized platform operations |
| Internal transfer fee | zero | global |
| Withdrawal fee | 0 through KES 200 inclusive; 2% of full amount above 200; fee on top | configurable approved policy |
| Fee revenue | dedicated platform fee account; provider costs separate | platform |
| Activation fee | KES 600, 300 Mission Support + 300 Registration; installments; disabled by default | Branch Admin |
| KYC enforcement | disabled by default; independent from activation fee | Branch Admin; delegated reviewer verifies |
| Administrator fee | exempt in administrative capacity; ordinary member activity subject to member rules | role/capacity |
| Group minimum | 1 member | global |
| MGR minimum | 2 active eligible participants | global |
| MGR default contribution | KES 500 | group executives propose; group governance confirms; next round |
| MGR allocation | 50% Branch share capital attributed to member; 25% CBO savings; 25% cycle pot | MGR only |
| Other contributions | 100% designated purpose; product-specific timing | approved product policy |
| Default late penalty | KES 100 once per overdue obligation | same group governance as amount changes |
| Partial funding | allowed; no overpayment | product rules |
| MGR payout | immediately upon complete pot, recipient obligation satisfied and integrity checks | automatic |
| MGR frequency | weekly/monthly initially | group policy |
| Auto-collection | 6 hours before deadline, authorized available amount | mandate |
| Strikes | 3 qualifying cycles trigger review; reset next round unless pending | governed |
| Eviction | group governance + CBO Admin confirmation, future MGR only | governed |
| Share value | KES 500/unit, residual capital tracked | approved capital rules |
| CBO subscription | KES 3,000 every four months | Foundation versioned policy |
| Personal goal withdrawal | 3 per member across goals per calendar year; completed full settlement exempt | approved exceptions |
| Group/CBO goal withdrawal | approved business proposal AND financial approval | scoped approval |
| Matching | up to 100%, disabled pending funded approved program | program policy |
| Approval quorum | one independent approval default; higher by amount/risk | Foundation/Branch |
| Approval TTL | 72 hours default; configurable | approved policy |
| Executive initiation | Chairperson, Secretary, Treasurer equal | scope |
| Destination approval | not required for authorized incoming transfer | source governs |
| Loan baseline | one active loan per borrower; one active guarantee per guarantor; fully secured; default 3x, approved up to 4x | product policy |
| Deployment | sandbox default | live readiness approval |
| Notification | PostgreSQL in-app + Resend email | optional SMS/push later |
| Wallet identifier | 16 uppercase alphanumeric characters, four groups of four, e.g. AB12-CD34-EF56-GH78 | unique server-generated |
| Username | lowercase alphanumeric first/last name, collision suffix 2–5 lowercase alphanumeric | unique server-generated |
| Recipient lookup | email, username or account number | scoped, privacy-preserving |

## Configuration values not yet approved
Do not fill production gaps with arbitrary constants: amount/daily/monthly limits, approval thresholds, grace duration, provider min/max, interest and accrual/rounding, fixed-deposit terms and minimums, loan pricing/tenor/default windows, dividend formula, matching budget and caps, investment terms, PIN lockout/recovery settings, custody partner and compliance. Sandbox fixtures may use clearly labelled nonproduction values. Persist policy version and effective date; do not retroactively alter active commitments. Use Africa/Nairobi as proposed business timezone for calendar dates, confirm against repository policy; store instants in UTC. Monetary rounding and remainder rules require explicit deterministic policy and tests before live use.

See [97 decisions](UVSE_FINANCE_DECISION_REGISTER.md), [activation matrix](UVSE_FINANCE_FEATURE_ACTIVATION_MATRIX.md) and [production gates](implementation/PRODUCTION_READINESS_GATES.md).
