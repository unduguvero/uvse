# Open configuration and implementation questions

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

All 97 questionnaire decisions are approved; the following are not reopened questionnaire decisions. Numeric and legal activation schedules are unapproved: see policy register and production gates. Do not guess. Sandbox labelled fixture defaults are permitted only where safe and test-specific.

- Exact monetary minor-unit split remainder rule for 50/25/25, percentage fee rounding and proportional recovery/dividend calculations: choose proposed deterministic approach, verify against existing policy, seek approval before live use.
- L03 requires recipient personally satisfy their own contribution obligation. Treatment of funding by fallback/guarantee vs personal payment was not explicitly settled; preserve recipient check, document interpretation and do not assume automatic payout if disputed.
- Define exact schedule anchoring, holidays/month-end handling, cutoff inclusivity, timezone (Africa/Nairobi proposed), and deterministic same-deadline tie-breaker. Use clock tests.
- Branch policy effective/grace values, approval thresholds, transaction limits, min/max, provider destination verification and PIN settings need approved configuration.
- Goal quota treatment for pending, failed and reversed operations and exceptional closure accounting must be defined with race-safe implementation; completed full settlement exemption remains mandatory.
- Scope of CBO guarantee authorization and member-attributed CBO savings recovery requires explicit contracts and restrictions; no cross-owner recovery without lawful consent.
- Chart of accounts, custody partner, capital ownership legal terms, dividend formula, interest rates, loan terms, program budget and matching caps, investments and live readiness require approval.
- Branch/Foundation wallet initiation and approval roles need explicit source-scope policy; do not infer from admin title.
- Actual repository architecture, job framework, endpoints and SDK names must be discovered locally; no migration or repo audit performed by this package.

Record owners, status, proposed decision and required evidence in the readiness control center. Continue independent backend work where safe; disable affected live actions until resolved.
