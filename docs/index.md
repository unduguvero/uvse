---
title: UVSE Engineering, Knowledge and Operations Hub
description: Seven-repository source audit, production readiness and secure implementation plan.
---

> **7 December 2026 audit status:** See the [action register](audit/AUDIT_ACTION_REGISTER_2026-12-07.json) and [evidence record](audit/AUDIT_EVIDENCE_2026-12-07.json). Four implementation PRs are merged; Mobile PR #12 remains open with Android CI pending. Production remains **NO-GO**.

> **KYC form addition:** [National ID/passport number and image/PDF evidence](readiness/kyc-national-id-passport-upload-2026-11-20.md) plus [optional paired KRA PIN/certificate review](readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md) are implemented on current feature branches. API passed 955 tests with zero skips on guarded disposable PostgreSQL; Mobile/Studio automated checks passed. Current Client/Admin Samsung captures cover Welcome, sign-in forms and invitation Step 1 only; KYC physical upload/review and independent security acceptance remain open. See the [production execution plan](delivery/production-execution-plan-2026-11-20.md) for verification details.

# UVSE — current production completion project

**Workspace baseline (owner verified 24 November 2026):** all seven independent repositories are checked out under `/home/mianni/Projects/unduguvero`; the repository transfer, history preservation and baseline synchronization are complete. The product evidence linked below is a 20 November snapshot. First-release priority remains **mobile-only (Client and Admin Expo apps + FastAPI)** and production remains **NO-GO**. Full interactive Control Center and hosted Starlight remain planned.

Start with the **[mobile-only launch scope](readiness/mobile-only-launch-scope-2026-11-20.md)** and **[full onboarding, Sanity consent and avatar requirements](readiness/mobile-onboarding-consent-avatar-2026-11-20.md)**, followed by [current production audit](status/production-audit-2026-11-20.md), [role and feature matrix](status/feature-matrix-2026-11-20.md), [production execution plan](delivery/production-execution-plan-2026-11-20.md), [Codex master prompt](UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md) and [root workspace setup](workspace/local-orchestration-and-agents.md).

This project prioritizes working, secure, accessible business/community/finance flows using existing NativeKit and SurfaceKit components. Historic screenshot/pixel parity is not a milestone gate. The API owns IAM, ledger, KYC, approvals and audit; client UI cannot authorize a business action by itself.

The [documentation index](README.md) links architectural, evidence, training, incident and historical records. Production release requires human legal/security/finance/operations/provider approval and actual deployment, not just a passing local test suite.
