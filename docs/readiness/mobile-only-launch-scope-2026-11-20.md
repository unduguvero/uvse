# UVSE mobile-only production launch — binding scope decision

> **Binding KYC form amendment (21 Nov clarification):** [National ID/passport numbers and optional KRA PIN + certificate](kyc-identity-numbers-kra-pin-certificate-2026-11-20.md). A submitted National ID case includes the ID number plus required front/back images or PDFs; a passport case includes its passport number and identity-page image/PDF. KRA PIN and certificate are optional as a matched pair for either route: accept neither, reject either alone, and if both are supplied require an authorized reviewer to manually check the official KRA PIN Checker. Do not call KRA programmatically. This working KYC feature does not remove the existing optional-KYC onboarding skip.

> **Additional mobile-only launch gate:** [National ID and passport image/PDF KYC submission](kyc-national-id-passport-upload-2026-11-20.md). Both Client/Admin onboarding must handle two separate ID images, a one/two-PDF ID option covering both faces, or one passport image/PDF, with owner-scoped validation. Sanity integration must be private Media Library or secured Studio access to encrypted FastAPI storage; **never** publicly retrievable Content Lake assets.

**Decision recorded:** 20 November 2026  
**Priority:** **Mobile-only first production release**. This document supersedes prior cross-platform launch assumptions in the UVSE hub.  
**Production authorization:** **NO-GO** until release owners close required gates. Scope prioritization is **not** deployment approval.

> **7 December 2026 scope reconciliation:** The owner-directed production audit confirms Android Client and Admin as the initial release. iOS and lending/loans are deferred. All other approved Finance and Grow features remain in scope, including work whose implementation or acceptance evidence is still incomplete. This supersedes the earlier conditional iOS wording below; it does not change the production NO-GO decision.

## Launch boundary

**Mandatory addition:** [Complete onboarding, Sanity legal consent and profile avatar design](mobile-onboarding-consent-avatar-2026-11-20.md). **Both mobile audiences** must finish invite/consent/profile/KYC/security/summary/activation. Avatars are optional to a user but **upload, change and remove must function** in Profile onboarding and Settings. The feature and its privacy acceptance are launch-critical.

**Mandatory identifier foundation:** [unique usernames, immutable wallet account numbers and scoped recipient lookup](identity-wallet-identifiers-recipient-lookup-2026-11-20.md). This work precedes completion of onboarding and wallet transfers; it extends current progress. Client and eligible Branch Admin send flows must search by email, username or account number and select from all currently authorized destination wallets.

**In scope for first release:**

1. **UVSE Client mobile** — invited Member audience and eligible executive appointments, with **full versioned legal consent from Sanity-approved content, profile avatar picker/upload/remove**, working onboarding, security, optional KYC, community, wallet/Finance, supported Grow programs, notifications and support access.
2. **UVSE Admin mobile** — invited Foundation/Branch/CBO/Group staff with the **same complete onboarding, approved Sanity legal consent and private profile avatar** flow, plus organization/community management, invitations, memberships, approvals, KYC review, secure settings, audit and finance operations appropriate to each actual role.
3. **uvse-api FastAPI** — authoritative IAM, legal consent, role/tenant policy, membership, finance, KES ledger, provider callbacks, contributions, Grow, notifications, audit and operations. Backend and database are indispensable even without a website.
4. **uvse-nativekit** — the versioned, verified mobile UI dependency; fix package issues only when they block Client/Admin function, security, compatibility or accessibility. Use existing patterns instead of a new visual overhaul.
5. **Service operations** — PostgreSQL, Alembic, secrets, TLS ingress/callback endpoints, Redis/outbox/workers, Resend/Daraja integrations, backup/PITR/restore, logs/alerts, incident/support procedures, signing and distribution of approved mobile builds.
6. **Sanity Studio legal publishing — mandatory narrow dependency** — Privacy and Terms are versioned, reviewed and approved in the existing Studio, then safely and deterministically exported through a trusted operator-controlled pipeline into FastAPI's immutable published-legal records. Mobile fetches via FastAPI; PostgreSQL owns user acceptance/audit, **not Sanity userConsent**. Sanity Portable Text hashes and API UTF-8 content hashes differ; both need independent verification and provenance. Studio editorial availability does not require shipping Admin/Client web applications.

**Deferred from the first mobile release unless the approved scope changes:**

- uvse-web **Admin and Client browser UI parity**; no secure Web BFF or full web feature migration required to declare the mobile-only scope complete.
- New uvse **Control Center**, hosted Astro/Starlight docs application, MCP operations gateway, Evidence Studio dashboard, generic UI refresh, HTML reference screenshot parity.
- New development in **uvse-surfacekit** or **uvse-design-tokens** purely to improve web aesthetics. Keep them in the workspace but do not make immutable SurfaceKit publication or web consumer acceptance a launch gate.
- Lending and loan products only. Keep loans outside this initial release and do not imply successful lending workflows. All other approved Finance and Grow features remain in scope, even when implementation or acceptance is incomplete; do not misclassify savings, investments, welfare, grants, shares, contributions, goals or other approved non-loan products as deferred. Account deletion or other genuinely unapproved modules remain outside scope unless separately approved.

**Platform policy:** Both **Android Client and Admin** applications are in scope for the initial release. Use the existing Samsung Android path for acceptance. **iOS is deferred and is not a launch gate**; no iOS acceptance is implied. Reopen iOS only after an explicit approved scope change, then require signed iOS app/device acceptance. Do not mark iOS passed based on Android.

**Approved session-lock policy (7 December 2026):** Lock the active Client or Admin business session immediately when the app leaves the foreground and after five minutes of foreground inactivity. Use device biometrics when enabled and available; cancellation, failure or unavailability must leave the session locked and offer the existing password-plus-TOTP sign-in. The lock is audience- and session-scoped, must not use the Wallet PIN, and must keep protected screens inaccessible while retaining route state. Treat OS-enrolled biometrics as enabled; no app-specific biometric opt-in was approved. This policy does not constitute device acceptance.

## Priority order

1. **Local workspace/tooling audit:** six active source roots, optional newly cloned uvse docs; parent Makefile, workspace definition, AGENTS, skills, code-review-graph, isolated lockfiles and non-destructive Git main parity. Lightweight work only; do not spend this milestone building a dashboard.
2. **API IAM, Sanity consent and private avatar:** complete and verify trusted Sanity-approved Privacy/Terms publication into FastAPI, exact version/hash acceptance, immutable consent, onboarding resumability, password reset/TOTP/recovery/PIN, profile photo own-only upload/change/remove, optional KYC and explicit summary activation. Guarded disposable PostgreSQL and device checks; no public avatar/KYC URLs.
3. **Mobile community/organization:** Client Member read/invite participation; Admin role-specific organization, Branch/CBO/Group, staff and executive appointments, create/edit/archive/lifecycle and permitted approvals. Full persistence and denied-action evidence.
4. **Mobile Finance and Grow:** KES ledgers, quote/send/internal transfer, deposit, withdrawal, approvals (including fixing dedicated Admin /approvals unavailable route), holds/reconciliation, contribution obligations/partial payment/reminders, goal/MGR states and valid source-side authorization.
5. **Provider and worker integration:** synthetic first, approved M-Pesa Daraja sandbox, bounded Resend, webhooks, retries/reversals, refunds, delivery/inbox/audit coverage, dead-letter and on-call evidence. No unapproved real financial writes.
6. **Signed mobile builds + security/recovery:** both apps installed and exercised with embedded release JS, actual physical device and in-scope access needs, API/DB/provider staging, secrets/TLS, separate database identities, backup+restore drill, security review, legal signoff.
7. **Recorded go/no-go:** approve exact Client/Admin version and digest, supported roles and channels, deployment environment, payout policy, rollback/support, release ownership; production funding and customer traffic only after explicit GO.

## Required end-to-end acceptance

For **every in-scope operation**: show the authorized actor, audience, active tenant/organization and data scope; request, audit, persisted result, inbox/outbox result, UI success/failure, and wrong-role/wrong-tenant/replay/concurrency protections. For money: show journal-balanced ledger, fee quote/version, hold, idempotent callback, appropriate approval and provider/settlement reconciliation. For recovery: prove expiry, rate limits, no account enumeration and revocation.

Use **existing NativeKit alpha.8 screens and API clients**. Do not count an opened BottomSheet, a mock balance, a canceled stepper, a debug Metro render or a passing isolated component test as completed production flow.

## Mobile-only release gate ledger

| Gate | Release-critical? | Closing evidence |
| --- | --- | --- |
| Client and Admin full onboarding, consent and security | **Yes** | Invitation, Sanity-approved current Privacy/Terms → FastAPI, independent checkbox acceptance, KYC optional, TOTP/recovery/PIN, summary, activation, device+Postgres wrong-role/expiry evidence |
| Sanity legal source → API published text and exact consent | **Yes** | Reviewed effective versions, deterministic Portable Text conversion, two hashes/provenance, operator-controlled publication and immutable consent; no fallback to draft/future-effective material |
| Own-profile avatar (optional field, functional feature mandatory) | **Yes** | Private encrypted/ACL storage, MIME/decode/EXIF stripping, own-only upload/replace/remove, onboarding + Settings preview, cross-user denial, nonblocking skip |
| Community/organization administration, membership and permissions | **Yes** | Scope-specific lifecycle writes with audit, invite, denial and persistence evidence |
| All approved non-loan Finance and Grow operations in first-launch scope | **Yes** | End-to-end ledger, approved policies, scoped approvals, required workers/providers and reconciled settlement; loans are deferred |
| M-Pesa/Resend/notifications/schedulers | **Yes when used** | Authorized sandbox callbacks, delivery/suppression, durable workers, alerts and support |
| Admin mobile approvals | **Yes where approval policy requires them** | Functional queue and real authorized decisions, not unavailable-state placeholder |
| Legal/custody/privacy, security, backups/restore, secrets, TLS and on-call | **Yes** | Written owner approvals, independent review, tested recoverability and operations |
| Android Client/Admin signed artifacts and distribution | **Yes** | Exact SHA/digest, release build install and device acceptance; delivery/rollback |
| iOS | **Deferred; not a launch gate** | No iOS evidence is required for the Android Client/Admin initial release; reopen only after an explicit scope change |
| uvse-web Admin and Client domain parity | **No — deferred** | Separate later web milestone, not mobile launch blocker |
| New Control Center, Starlight site, MCP gateway | **No — deferred** | Separate future workstream |
| SurfaceKit release and token redesign | **No unless mobile runtime depends on it** | Keep maintained but not on mobile launch critical path |

## Reprioritization instructions for Codex

Start with [the current Codex master prompt](../UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md) and [mobile-first production execution plan](../delivery/production-execution-plan-2026-11-20.md). Do **not** spend initial milestones implementing uvse-web authentication or browser Finance/Community parity. Audit uvse-web only to identify the legal-document/Sanity or other indispensable dependencies for mobile onboarding, with sharply scoped maintenance if needed. Keep existing SurfaceKit and design token projects unchanged unless mobile-critical breakage is documented.

The first released product is a working, secure **Client and Admin mobile system backed by FastAPI**, not an all-platform feature checklist. A deployment is never automatically authorized by a passing test suite.
