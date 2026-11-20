# UVSE production-readiness audit — 20 November 2026

> **New audit gap:** Current FastAPI KYC contracts/models lack a typed National ID number, KRA PIN and certificate kind; [National ID number + KRA certificate amendment](../readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md) specifies secure server-backed forms, PDF/image support and matching reviewed evidence. It has not been implemented/tested. Preserve optional KYC onboarding policy and do not leak identifiers in ordinary Sanity assets.

> **Additional identified gap:** [Full image/PDF national ID/passport intake with private Sanity review](../readiness/kyc-national-id-passport-upload-2026-11-20.md). The KYC service currently accepts JPEG/PNG encrypted images, not PDFs. Sanity standard dataset assets remain publicly fetchable by URL even in a private dataset, so sensitive KYC media must use approved private Media Library or authenticated encrypted backend storage with scoped Studio review.

**Launch scope decision (20 November): MOBILE-ONLY first production release — Client/Admin Expo + FastAPI + actual operational/legal dependencies. [Binding scope](../readiness/mobile-only-launch-scope-2026-11-20.md). Web Admin/Client parity and SurfaceKit adoption are **deferred**, not production blockers.**

**Scope:** six active Undugu Vero repositories on GitHub main; the separate UVSE coordination repository is the documentation destination, not yet cloned locally. **Decision: NO-GO for production.** This document is a code-tree/documentation audit, **not** a fresh execution of every test or any live provider, device, deployment or security check.

## Active workspace and source commits

| Active repository | Inspected GitHub main commit | Established ownership and evidence | Critical remaining work |
| --- | --- | --- | --- |
| [uvse-api](https://github.com/miannilisso/uvse-api) | [3b143ca](https://github.com/miannilisso/uvse-api/commit/3b143ca876eae31e8f7150bfaca68989a565c82b) | Independent FastAPI, SQLAlchemy, Alembic, IAM/onboarding, community, ledger, finance, notifications, audit, contributions and MGR routes | Production infrastructure and finance rails, coverage of roles/permissions/approvals, real provider, operational and compliance acceptance |
| [uvse-design-tokens](https://github.com/miannilisso/uvse-design-tokens) | [34bc989](https://github.com/miannilisso/uvse-design-tokens/commit/34bc989be190ee19b5ecb4434fa9f0d6a5c767ee) | Standalone 0.1.0 token foundation | Reconcile stale package naming/adoption guide; approve canonical web/native token mapping and artifact delivery |
| [uvse-mobile](https://github.com/miannilisso/uvse-mobile) | [1fc962a](https://github.com/miannilisso/uvse-mobile/commit/1fc962af9d4edbe34c3dd27d9e951ca12364a957) | Expo Client/Admin, generated FastAPI contracts, NativeKit and working code paths for onboarding, community, finance and Grow | Complete/verify all real mutations and approvals; real device/provider tests, production signing, release QA |
| [uvse-nativekit](https://github.com/miannilisso/uvse-nativekit) | [840490d](https://github.com/miannilisso/uvse-nativekit/commit/840490d1d77f6966e6cfbf1694c1058c05332889) | Independent Gluestack/NativeWind Expo design system; published-to-local-artifact core 0.2.0-alpha.8 with checksum | Release provenance, dependency risk, iOS/tablet/screen-reader and production consumer acceptance |
| [uvse-surfacekit](https://github.com/miannilisso/uvse-surfacekit) | [f13b024](https://github.com/miannilisso/uvse-surfacekit/commit/f13b0243a6ded1871bb30a49f1ce987e7c0f28a6) | React 19, 61 components, 12 patterns, 73 stories; isolated Next/Vite/Astro/Starlight tests | Immutable release/pin, downstream web app integration, full host acceptance, newer-main test verification |
| [uvse-web](https://github.com/miannilisso/uvse-web) | [204114a](https://github.com/miannilisso/uvse-web/commit/204114a6d9f9d3bedbe1578041f7ecdff419fac6) | Three Next.js shells (Admin, Client, Sanity Studio), liveness bridge to API | Replace stale Django-first assumptions, implement real FastAPI BFF/auth and role-based community/finance/admin web operations |

**Workspace interpretation:** Six repositories remain active. The user said the older generic SurfaceKit and deprecated Django repository were removed; **uvse-surfacekit remains active** because it was explicitly named. Do **not** reintroduce generic surfacekit or undugufcms as workspace roots or dependencies. Preserve historical references only for migration documentation.

**UVSE hub repository:** [miannilisso/uvse](https://github.com/miannilisso/uvse) is not yet cloned on the workstation. It stores cross-repo documentation and future coordination tooling; it is **not** a seventh pre-existing local root. A clone into ~/Projects/undugu-vero/uvse is optional first setup and must not be silently assumed done.

## Key verification evidence and source discrepancies

### API

- Actual API routing composes IAM, factor recovery, community, audit, notifications, Client/Admin finance, transfer/withdrawal requests, deposits/callbacks, reversals, contribution programs, MGR and workspaces through [src/uvse_api/api/router.py](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/api/router.py). Most business code is **not** an empty stub.
- The 20 November Mobile [migration status](https://github.com/miannilisso/uvse-mobile/blob/main/docs/nativekit-migration/MIGRATION_STATUS.md) records **885 API tests passed against guarded disposable PostgreSQL** at 127.0.0.1:32768/uvse_foundation_test, plus Alembic upgrade/check, after the password-reset/invitation update. This **supersedes for that checkpoint** the 17 November [212 passed / 662 skipped](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md) result with PostgreSQL tests disabled. The auditor did not independently run either suite and cannot claim the same results at subsequent commits.
- Latest API main added invitation verification and password recovery, including a password-reset migration (0045). Source includes digest/one-use proof design and tests elsewhere; independent security review, reset enumeration/replay cases and operator workflow remain release gates.
- **Documentation conflicts:** [API README](https://github.com/miannilisso/uvse-api/blob/main/README.md) still says Finance/Communications unavailable, while API router and finance tracker show implemented Finance/Notifications code; the [domain catalog](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/domains/registry.py) still labels finance/organizations/communications/support/analytics planned and IAM partial. Reconcile the catalog as a **catalog semantics vs actual endpoint** decision before changing it; do not simply mark everything active.
- The [production go/no-go decision](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md), recorded 17 November, remains **NO-GO** pending a newer approved decision. It blocks legal/custody/privacy; real Daraja/Resend acceptance; hosting/TLS/secrets/backup/PITR/restore; monitored workers, on-call/support and incidents; independent security review; recipient/action audit coverage; and full device/release/role-scope verification.

### Mobile and NativeKit

- [Mobile main](https://github.com/miannilisso/uvse-mobile) is now on NativeKit **0.2.0-alpha.8**, SHA-256 **b0cbde0304efe43a5fb389548cda077755b41eb485d575a9844a51852a61e5b8**. The former 0.2.0-alpha.6 checkpoint in older hub docs is superseded.
- On 20 November: invitation recipient binding, password reset, MFA/recovery segmented OTP, improved onboarding, profile/account editing and fixed-action BottomSheets were implemented. [Mobile status](https://github.com/miannilisso/uvse-mobile/blob/main/docs/nativekit-migration/MIGRATION_STATUS.md) reports contracts, lint, typecheck, test and Expo web exports passed. Client **119**, Admin **109**, runtime **67**, API client **71**, auth **64**, contracts **4**, and boundary **22** are separately reported test groups.
- One Samsung SM-A165F development-client check verified **seeded** Client/Admin authentication and scoped forms. No saved profile/KYC, password recovery, consent, PIN, real provider or finance mutation was performed during that device run. Reference HTML screenshot parity was **explicitly deferred** on 20 November; do not make visual polishing an MVP release blocker.
- Mobile has numerous real API clients, community CRUD surfaces, contributions and MGR read/write paths. However, the [Admin approvals route](https://github.com/miannilisso/uvse-mobile/blob/main/apps/admin/app/approvals.tsx) currently renders **MobileFeatureUnavailable**. Finance Deposit/Send/Withdraw **stepper entry sheets** have been observed on device but were canceled, not transaction-accepted. Missing route acceptance must be mapped to **existing** endpoints before authoring new ones.
- [NativeKit consumer integration](https://github.com/miannilisso/uvse-nativekit/blob/main/docs/CONSUMER_INTEGRATION_UVSE.md) confirms alpha.8 local immutable artifact and packed Android smoke; its [STATUS.md](https://github.com/miannilisso/uvse-nativekit/blob/main/STATUS.md) still opens with a stale alpha.6 checkpoint. Update source-owned release docs without erasing historical checkpoints. All NativeKit core/extension packages remain prerelease; live release, signing and broad accessibility/device QA open.

### Web, SurfaceKit and tokens

- [uvse-web](https://github.com/miannilisso/uvse-web) has a Next.js Admin page, Client page and Studio; the Admin/Client route trees show just /api/platform-health for server transport. The [backend integration document](https://github.com/miannilisso/uvse-web/blob/main/docs/architecture/backend-integration.md) still presumes Django as authority. Reconcile to **FastAPI-only** target and implement distinct Admin vs Client session/cookie/BFF boundaries, with server-side authorization.
- SurfaceKit's earlier local acceptance recorded **212/212** component, **12/12** isolated consumers, **306/306** Storybook browser accessibility checks, and five Astro/Starlight checks; licenses (89) and notices passed. Remote main later advanced to f13b024. Nothing observed confirms uvse-web imports @uvse/surfacekit or a packaged immutable production release. Avoid rebuilding the component library; reuse its public imports and patterns when wiring web UI.
- [uvse-design-tokens README](https://github.com/miannilisso/uvse-design-tokens/blob/main/README.md) still references **@nwl/surfacekit**, **@undugu/design-tokens** and an old "forthcoming @uvse/surfacekit" adapter. These are stale for the current repo set. Decide whether NativeKit controls native semantic tokens while @uvse/design-tokens provides neutral web primitives; test and document precedence. Do not restore old UI-kit packages to Mobile.

## Evidence-based functional gaps

See [detailed capability and role matrix](feature-matrix-2026-11-20.md). Priority is **functional business/community/finance operations, security and traceable persistence**, not visual perfection.

1. **FULL ONBOARDING + SANITY CONSENT + AVATARS (first launch vertical):** both audiences must complete invitation → latest legally approved Sanity Privacy/Terms exported into immutable FastAPI publication → separate explicit PostgreSQL consent → personal profile **with optional own-private avatar upload/change/remove** → optional KYC → MFA/TOTP/recovery/PIN → versioned summary and atomic activation. Sanity's Portable Text hash differs from API's published plain-text hash and must be mapped/verified, not treated as equal. Current API/Mobile already support many stages, but the **Sanity-to-API approved publishing bridge and avatar API are not verified**. Device/API negative and final-activation evidence pending. [Full requirements](../readiness/mobile-onboarding-consent-avatar-2026-11-20.md).
2. **Organizations and people:** Foundation -> Branch -> CBO -> Group structure; invitations and join responses; membership, staff, roles, executive appointments, safe move/archive/restore where supported; scope denial, revocation and audit. Do not invent blanket CRUD unsupported by real policies.
3. **Wallet finance:** exact KES ledger, balances, transaction history, statements, fee quotes, member transfers, executive and administrator source/destination rules, split/bulk transfers, approval decisions, holds and reconciliation. Exercise mutations against **disposable PostgreSQL** with assertions on journal, balances, idempotency, approvals, notifications and replay/wrong-scope denial.
4. **Providers:** Client M-Pesa STK deposit and Admin-approved withdrawal/B2C need actual sandbox callbacks, ambiguity/status query, cancellation/reversal, settlement and reconciled ledger results. Real provider actions require separately approved operator and bounded sandbox details; never silently trigger payouts.
5. **Grow:** contributions, enrollment, partial payments, recurring cycles, goal/escrow, MGR invitations, sequence, disbursement, release/refund and independent custodial approval, while unimplemented savings/loans/investments remain honestly disabled.
6. **Audit/notifications:** recipient/event mapping for sensitive dynamic actions, in-app inbox, email outbox, Resend provider and webhook suppression, durable scheduler, retries, dead-letter/alert, privacy/redaction and retention.
7. **Support, administration and reports:** implement a minimal auditable cases/disputes/recovery workflow or formally approved external staffed process; actionable Admin approvals queue, search/filter/pagination, operational reports, exports and an incident escalation path.
8. **Web parity — DEFERRED:** uvse-web Admin/Client browser functionality is **not a first mobile-release gate**. Preserve only any necessary Sanity/legal editorial publishing dependency for lawful mobile onboarding; do not spend launch-critical engineering capacity migrating Next.js shells.
9. **Operations:** production deployment, network/TLS, secrets, role-separated DB migration/runtime users, backup/PITR and restore drill, operational SLO/monitoring, workers, CI/build provenance, Android release signing and incident procedures.
10. **Legal/security:** accountable financial/custody/privacy/escrow review in Kenya, data retention/consent, independent security assessment, threat model, staff escalation and sign-offs.

## Cross-repo risks and blockers

| Severity | Risk | Disposition |
| --- | --- | --- |
| P0 | Money workflow authority, idempotency, reconciliation, callback/reversal safety | Preserve Finance-owned Postgres ledger; evaluate every flow with real persistence tests and sandbox evidence |
| P0 | Cross-audience and cross-tenant privileges | Per-request FastAPI authorization, role matrix, negative tests; mobile/web show only allowed actions |
| P0 | Legal/escrow/provider and customer-funds governance | Written external review and approved bounded rollout required; **cannot be completed through code alone** |
| P0 | Secret/TOTP/PIN/KYC leak | Client/server boundary, private document encryption, log redaction, threat review |
| P0 | Incomplete webhook/worker/recovery/backup operations | Independent staging/provider tests, monitored workers, tested restore and rollback |
| P1 | Inconsistent repo docs and domain registry | Focused owner-repo updates after inspecting source; hub carries explicit current discrepancies |
| P1 | Admin approvals route unavailable | Wire existing API safely, ensure capability-gated scopes and tested action result |
| DEFERRED | No API-backed Web Admin/Client parity | Post-mobile milestone; **does not block the approved mobile-only launch**. Verify legal-document publishing separately if in scope. |
| P1 / DEFERRED | NativeKit/SurfaceKit release gates | **NativeKit** package/device/signing/a11y is mobile-critical; **SurfaceKit** web release and host adoption are deferred. |
| P2 | Outdated screenshot alignment or cosmetic UI polish | Deferred; only fix presentation that blocks use, accessibility or correct state |

## Local workspace state limitation

The user reports all **six local repositories on main**, but the remote audit cannot inspect their local HEADs, dirty files, unpushed commits, root Makefile, VS Code multi-root settings, code-review-graph index or installed agent skills. Codex must first inventory those on the local machine using non-mutating commands. **Never clone old generic surfacekit or undugufcms**, and never run Git reset/clean/force-push to manufacture parity.

## Exit criteria for this audit

This is a baseline decision record. **Not production-ready** until critical role-by-role scenarios, Postgres-backed financial invariants, provider sandbox, workers/notifications, deployed security, backup/restore, legal/operations owner signoffs and production-device workflows are verified. Reevaluate GO/NO-GO only after matching evidence is captured. The approved release owner—not the assistant—must authorize go-live.
