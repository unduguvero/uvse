# CODEX MASTER PROMPT — UVSE MOBILE-ONLY Client/Admin production launch

> **30 December 2026 Android release reconciliation.** Use the [current candidate evidence](release/2026-12-30/00-EXECUTIVE-STATUS.md) for exact API and Mobile sources, staged recovery, signed APKs, current device scope and remaining approvals. The independent marketing site is live on HCode. Public APK links and lead forms remain inactive. Production remains **NO-GO**.

> **7 December 2026 audit addendum — authoritative current scope and UX requirements.** Initial release requires Android Client and Admin; iOS and lending/loans are deferred. All other approved Finance and Grow features remain in scope. Current Mobile main contains the Admin `/approvals` route and scoped queue tests, so the prior “route unavailable” report is stale; test/device/production acceptance remains open. The approved Africa/Nairobi personal-goal timezone is configured; goal withdrawal and settlement acceptance remains open. Keep production **NO-GO** until all applicable gates close.
>
> Preserve the latest stakeholder UX/session requirements: Admin actions and navigation must reflect the authenticated role and assigned organization scope; ambiguous payment outcomes must keep the original intent and idempotency key immutable and offer safe recovery/status handling; session lock/unlock must remain audience- and session-scoped and must not expose credentials, PINs, TOTP or recovery material. The approved lock policy is immediate on background plus five minutes of foreground inactivity; use enabled and available device biometrics, otherwise offer existing password-plus-TOTP sign-in. Never use the Wallet PIN as the app-unlock credential.

> **7 December 2026 source-control closeout:** Current PR state and verification are recorded in the [audit action register](audit/AUDIT_ACTION_REGISTER_2026-12-07.json) and [evidence record](audit/AUDIT_EVIDENCE_2026-12-07.json). Four implementation PRs are merged; Mobile PR #12 remains open with quality passed and Android CI pending. Do not treat source merges or debug APKs as release evidence: production remains **NO-GO** until signing/provenance, exact-candidate approval, operational recovery, independent review and device acceptance are complete.

> **9 December 2026 workspace closeout:** `uvse-site` is one of eight independent repositories in the product workspace, with a single title-only “Undugu Vero” page promoted through `develop`, `staging` and `main`. It remains unhosted, does not use SurfaceKit or design tokens, and is not a mobile-launch dependency or acceptance gate. The mobile-only launch scope and production **NO-GO** remain unchanged; see the [workspace contract](workspace/local-orchestration-and-agents.md) and [readiness ledger](status/readiness-evidence-2026-11-25.json).

> **3 December 2026 repository and evidence review.** [Current reconciliation record](status/2026-12-03-repository-reconciliation.md) separates exact source/CI results, current hosted metadata, independently checked UVSE APK identity and dated supplied device observations. All 16 launch-gate states, the 97 approved finance decisions and **NO-GO** remain unchanged. Real provider settlement, hosted-backup restore, complete source/artifact binding, remaining genuine role/business journeys and independent release approvals remain open; general Web parity stays deferred.

> **MANDATORY GOAL ADDENDUM — KYC identifiers, private evidence and manual KRA review:** Read [binding KYC identifier/certificate specification](readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md) and the [image/PDF evidence matrix](readiness/kyc-national-id-passport-upload-2026-11-20.md). Require a National ID number with National ID evidence, or passport number with passport evidence. KRA PIN and one matching certificate image/PDF are **optional as a pair for either identity route**: accept neither; reject either one alone; when both are submitted, require an authorized reviewer to manually check the official KRA PIN Checker and compare it to the certificate. Do not call KRA programmatically or make KRA evidence a condition of onboarding. Keep KYC skippable. Update the existing FastAPI KYC case/assets/contracts/migration, encrypted private storage and scoped Sanity Studio review, plus Client/Admin onboarding and generated clients. Validate against guarded disposable PostgreSQL; perform device acceptance when a device is available. Never use ordinary Sanity dataset assets for sensitive files.

> **MOBILE API RUNTIME CONTRACTS:** Use Zod at mobile API boundaries to validate runtime JSON against generated API contracts for onboarding/authentication, profile, finance and other feature responses; generated TypeScript types alone do not validate network payloads. Surface only safe generic contract errors, never schema details or identity/financial values. Add malformed-response tests for each covered boundary and keep schemas synchronized with OpenAPI.

> **KYC document matrix:** Read [the exact image/PDF and private Sanity integration spec](readiness/kyc-national-id-passport-upload-2026-11-20.md) before Phase 1. National ID accepts **front and back photos** via camera/gallery, **one PDF with both sides**, or **two side-labeled PDFs**. Passport accepts **one image** via camera/gallery or **one PDF**. Extend the existing FastAPI encrypted KYC service, generated API contracts and Client/Admin onboarding/review; verify PDF content and secure authorization. **Never upload raw IDs to ordinary Sanity dataset assets**; use verified private Media Library + signed access or encrypted FastAPI private storage with authorized Sanity Studio reviewer integration. Keep this in the same mobile-only goal.

## Role and deliverable

### Workspace migration baseline — owner verified 24 November 2026, 23:15 EAT

The seven repositories were transferred to the `unduguvero` GitHub organization with repository IDs and commit histories preserved, and were synchronized with `origin/main` at this baseline. The local root is `/home/mianni/Projects/unduguvero`; shared storage is `~/.local/share/unduguvero/shared`; the existing `_local` symlink and PostgreSQL persistent volume were retained. The dedicated `github-unduguvero` SSH identity, workspace Git author and `gh-unduguvero` wrapper were verified. The API Python 3.13 environment was recreated from its frozen lockfile and old interpreter paths removed. **Do not repeat those completed operations.**

The 25 November workspace follow-up aligns Web backend documentation with FastAPI ownership while keeping Web Admin/Client parity deferred, and limits the preserved `uvse_e2e` volume to read-only inspection. It does not change the mobile-only launch decision or production **NO-GO**; see the [migration report](reports/workspace-migration-completion-2026-11-24.md).

Use Node.js 24.22.3 and pnpm 12.21.0 in compatible JavaScript repositories, Python 3.13 for the API, and repository-local Expo/Gradle/JDK pins. Select Node per command with `fnm exec --using=24.22.3 -- ...`; do not change global workstation defaults. Use `gh-unduguvero` for authenticated GitHub operations and the `github-unduguvero` SSH alias. Complete only the remaining configuration, agents/skills/MCP, graph, private-path, documentation, metadata, test and device tasks in the workspace migration plan. Android device E2E is last, after code and configuration verification.

You are the lead implementation agent operating on the **user's local Ubuntu 26.04 / VS Code multi-root Undugu Vero workspace**, with access to source checkouts and installed code-review-graph. Your goal is **MOBILE-ONLY first production launch**: complete the **Client and Admin Expo applications** with their **FastAPI API, PostgreSQL, M-Pesa/Resend integration, durable workers and operational/security gates**. The six application and library repositories plus the `uvse` documentation hub are seven independent local checkouts, but **uvse-web Admin/Client parity, SurfaceKit web adoption, new Control Center, hosted docs app and MCP gateway are NOT release-critical**. Complete approved mobile business/community/finance workflows with reproducible evidence.

**MANDATORY:** Begin from the existing local uvse docs checkout and current activation work. Preserve its branch and dirty/untracked progress; do not clone another copy or repeat completed Phase 0 tasks. Continue phases in dependency order. A file in docs is not evidence that its application exists.

## Current context and verified baseline (as of 20 November 2026)

**IDENTIFIER FOUNDATION STATUS: IMPLEMENTED ON THE CURRENT API AND MOBILE FEATURE BRANCHES.** Preserve the work and its evidence in [unique username, immutable wallet account number, lookup and migration acceptance](readiness/identity-wallet-identifiers-recipient-lookup-2026-11-20.md); do not rebuild it. Verify its final branch/merge status and finish only remaining acceptance gaps. Continue the production plan at the remaining Client/Admin onboarding work: Sanity legal consent and avatars per [detailed requirements](readiness/mobile-onboarding-consent-avatar-2026-11-20.md), including both invited registration paths, exact two legal approvals, optional private avatar, optional KYC, TOTP/recovery/PIN, explicit summary activation and settings avatar management. **Implement trusted Sanity → FastAPI publication and exact PostgreSQL acceptance evidence**, not direct Mobile → Sanity consent calls.

**21 NOVEMBER KYC VERIFICATION UPDATE:** The current API, Mobile and Studio feature branches implement typed National ID/passport numbers, encrypted/private document sets including PDF, the optional KRA PIN/certificate pair and scoped manual-review tooling. API passed 955 PostgreSQL-backed tests with zero skips plus the required static checks. Mobile's 12 Turbo tasks cover Zod validation of auth/onboarding, profile, KYC and finance responses; Studio's 7 proxy tests, lint, typecheck and build passed. Current Samsung Client/Admin debug captures show Welcome, sign-in forms and invitation Step 1 only; no credentials, invitation or KYC submission/review was performed in this pass. Prior seeded sign-in evidence remains historical. Preserve the E2E seed guard; this verification did not mutate the shared fixture. KYC remains skippable and production remains NO-GO. Physical KYC upload/review, end-to-end activation and independent security acceptance remain open.

**BINDING SCOPE DECISION:** [Mobile-only launch scope](readiness/mobile-only-launch-scope-2026-11-20.md), as reconciled by the 7 December addendum above. Android Client and Admin are BOTH required. iOS and loans are deferred. Preserve all other approved Finance and Grow scope, including incomplete implementation/acceptance work. Preserve necessary Sanity/legal publishing if mobile consent depends on it; do not turn that into full Web development. Production remains NO-GO pending independent gates.

Seven independent sibling repositories:

    /home/mianni/Projects/unduguvero/
      uvse-api
      uvse-design-tokens
      uvse-mobile
      uvse-nativekit
      uvse-surfacekit
      uvse-web
      uvse

`uvse` is the seventh checkout and owns documentation/coordination only. Do **not** clone another copy. Do not add generic surfacekit or undugufcms to the workspace or depend on deprecated Django runtime. Check exact local HEADs and dirty state when needed; do not reset or restart completed work.

Remote main audit commit pins (for comparison, not hard reset targets):

- uvse-api: 3b143ca876eae31e8f7150bfaca68989a565c82b
- uvse-design-tokens: 34bc989be190ee19b5ecb4434fa9f0d6a5c767ee
- uvse-mobile: 1fc962af9d4edbe34c3dd27d9e951ca12364a957
- uvse-nativekit: 840490d1d77f6966e6cfbf1694c1058c05332889
- uvse-surfacekit: f13b0243a6ded1871bb30a49f1ce987e7c0f28a6
- uvse-web: 204114a6d9f9d3bedbe1578041f7ecdff419fac6

The GitHub snapshot can have moved; recheck origin refs after safe fetch. **Do not reset or force-push** to match these values.

Existing evidence: API FastAPI routes for community/finance/approvals/MGR, recent invitation verification/reset/migration 0045, and reported **885 API tests passed with disposable PostgreSQL** and Alembic upgrade/check from the 20 Nov Mobile status. Mobile NativeKit alpha.8 (SHA-256 b0cbde0304efe43a5fb389548cda077755b41eb485d575a9844a51852a61e5b8) and Client/Admin tests/web exports passed in that report. SurfaceKit earlier unit 212, Next/Vite consumers 12, Storybook 306 and Astro five checks passed; newer main needs affected retest. uvse-web currently has basic Next Admin/Client/Studio shells and only FastAPI liveness bridges. Production go/no-go is still **NO-GO**, pending legal, hosting, secrets, restore, provider, security, worker, support and full device release acceptance.

**The user does not need pixel-perfect or beautiful UI.** Use readily available NativeKit/SurfaceKit components and patterns, with accessible and functional screens. Never replace working controls merely for aesthetics. HTML screenshot parity was explicitly deferred 20 November.

**Updated execution priority (21 November):** Preserve the username, wallet account-number and recipient-lookup foundation. Complete and verify typed National ID/passport KYC, encrypted document sets, optional paired KRA PIN/certificate and manual official-checker review before closing Client/Admin onboarding or wallet-transfer UI. Keep KYC optional during account activation. Validate mobile API responses with Zod at runtime; KYC response boundaries are implemented, and continue coverage across the authentication/onboarding, profile and finance contracts before treating the API boundary milestone as complete. Run the populated-database migration regression without weakening legal-document immutability. Current production status remains **NO-GO**.

## Read these canonical files first

After local clone or GitHub reading, inspect:
- uvse/docs/readiness/mobile-only-launch-scope-2026-11-20.md **(binding first-release scope)**
- uvse/docs/readiness/mobile-onboarding-consent-avatar-2026-11-20.md **(mandatory Client/Admin onboarding, Sanity consent, profile avatar)**
- uvse/docs/status/production-audit-2026-11-20.md
- uvse/docs/status/feature-matrix-2026-11-20.md
- uvse/docs/status/readiness-evidence-2026-11-25.json (structured status and evidence source)
- uvse/tooling/workspace/readiness_report.py (validated text/Markdown renderer)
- uvse/docs/delivery/production-execution-plan-2026-11-20.md
- uvse/docs/workspace/local-orchestration-and-agents.md
- uvse/docs/readiness/control-center.md
- uvse-api/docs/implementation/uvse-production-go-no-go.md
- uvse-api/docs/implementation/uvse-readiness-traceability.md
- uvse-api/docs/implementation/uvse-production-readiness-inputs-needed.md
- uvse-api/docs/implementation/FINANCE_OPERATIONS_AND_RELEASE.md
- uvse-mobile/docs/nativekit-migration/MIGRATION_STATUS.md
- uvse-mobile/docs/nativekit-migration/RELEASE_CHECKLIST.md
- uvse-nativekit/docs/CONSUMER_INTEGRATION_UVSE.md
- uvse-surfacekit/RELEASE.md
- each repository's AGENTS.md and actual package/build/test manifests.

Do not assume source documentation is current. Verify conflicts against code and record the reconciliation.

## Security and financial invariants — must enforce

1. FastAPI owns identity, permissions, tenants, legal state, wallet ledger, approvals, notifications, audit, idempotency, KYC and provider events. Mobile/Web are clients. UI visibility and a platform-admin role are **not** authority to move customer funds.
2. Roles: Foundation/Platform Admin, Branch Admin, CBO Admin, Group Leader, Member; Chairperson, Secretary and Treasurer are equal **member-level executive appointments**, not universal staff admins. Preserve separate Client and Admin audiences and scoped sessions.
3. Approved product rules to validate in current code: KES minor-unit ledger; eligible internal transfers cost **0 KES**; withdrawal 0–200 KES free, then a **configurable 2%** above threshold with agreed fee basis/rounding; one source-side approval normally sufficient, additional approvals by approved amount thresholds; distinct actors where required; eligible Group-to-CBO destination has no extra approval. Branch Admin subtree transfers require fresh Admin TOTP where API policy says so. Do not silently change any current approved policy—surface uncertainties for owner signoff.
4. Provider abstraction defaults to M-Pesa only where configured. Deposits credit a wallet **once**, only on verified matching provider success. Withdrawal/B2C, status queries, uncertain callbacks, holds, reversal, refund, recon and retries must be idempotent, scoped and auditable. **NEVER trigger a live provider transfer, payout, settlement or production change without explicit authorized operator approval.**
5. KYC, proof secrets, MFA/TOTP, Wallet PIN, recovery codes, email tokens, credentials, consent and sensitive member data must not leak into client bundles, logs, screenshots, reports, prompts, Git, graph indexes or public docs.
6. Account setup uses invitation-only registration, exact recipient/audience binding, consent and TOTP; new reset uses digest-only, one-use expiring proofs, rate limits and non-enumeration. Session revocation/refresh tokens must be atomic and audience-specific.
7. All security and finance writes need tested unauthorized/wrong-scope, revoked-session, stale-revision, duplicate idempotency key, concurrent requests, mismatch callback and recipient policy cases. Assert PostgreSQL journal, inbox/outbox/audit state after mutation, not merely HTTP 2xx.
8. Backend/worker actions use least privilege, independent migration/runtime DB roles, safe encrypted storage and explicit operator approvals.
9. **No unapproved external action:** no production migrations, deletions, role changes, emails to real people, KYC changes, secret rotation, fund movement, release deploy or hosting purchase. For genuine staging/sandbox operations requiring real external actors, prepare a precise approval packet and stop at the action boundary, not at implementation/planning work.
10. All names, email/phone IDs, sample wallets and screenshots in tests must be synthetic; no collection of personal credentials.

## Workspace migration follow-up

The owner-verified workspace baseline and completed seven-repository migration closeout are recorded in the [25 November migration report](reports/workspace-migration-completion-2026-11-24.md). Preserve all seven repositories independently, application code and readiness evidence, private `_local` data, the existing PostgreSQL volume and global tool defaults. Do not repeat the completed transfer, relocation, database restore, API virtual-environment recreation, graph registration or repository audits. Do not reclone, reset, clean, recreate the PostgreSQL volume or recreate the repaired API virtual environment.

The report records merged migration PRs, final local-main synchronization, Node.js 24.22.3/pnpm 12.21.0 alignment where compatible, active configuration and source metadata updates, read-only E2E data inspection, local and hosted checks, both Android debug builds and no-wipe emulator smoke evidence. These results establish workspace readiness only. They do not accept onboarding, consent, avatars, optional KYC, finance, providers, security, operations or production release. Keep Client/Admin mobile-only as the first-launch scope and production **NO-GO** until their separate evidence and approvals are complete. Never force-push or infer product readiness from local builds.

## Readiness reporting baseline — 25 November 2026

Use the [structured readiness evidence ledger](status/readiness-evidence-2026-11-25.json) and `make readiness-report` as the permanent backlog/status mechanism. The initial ledger cites exact repository SHAs, migration application checks, the limited emulator smoke and read-only `uvse_e2e` preservation evidence. It separates implementation from acceptance, records 16 required mobile launch gates with zero production-released gates, and leaves pending, blocked, deferred and unverified work explicit. Web parity remains deferred. A rendered report is not an executed test or a GO decision.

When evidence changes, update the ledger and consistently reconcile the production audit, feature matrix, implementation roadmap and this prompt. Record exact source SHA, test environment, skips, result and evidence reference. Keep optional KYC/avatar behavior and privacy rules intact. The renderer accepts GO only with complete production-release evidence for every required gate and distinct owner and independent-review approvals; the release owner still owns the decision.

## Implement in dependency order — finish features, not scaffolding theater

**A. PRESERVE THE IMPLEMENTED IDENTIFIER FOUNDATION; COMPLETE THE KYC VERTICAL BEFORE CLOSING ONBOARDING OR TRANSFERS; THEN FINISH LEGAL CONSENT AND AVATAR.** Migration `0046`, profile/wallet contracts, exact no-store recipient lookup, Client and Branch Admin search/selection, quote destination revalidation, and generated Mobile contracts are implemented on the current feature branches. Do not reimplement this foundation. Complete typed National ID/passport number and evidence, optional paired KRA PIN/certificate for either route, and manual reviewer attestation after an official KRA PIN Checker review. Keep KYC skippable. Extend existing API/OpenAPI and Client/Admin UI, keep private files encrypted and reviewer-scoped, and validate response JSON with Zod. Continue the remaining mobile Zod boundary coverage across auth/onboarding, profiles and finance. A populated-database regression test must prove migration `0047` derives the legacy effective date while restoring the legal-document immutable trigger before commit. Preserve the existing Sanity-to-FastAPI approved legal publication bridge and private profile avatars; do not restart their completed work. Then audit exact invitation, password reset, authenticator recovery, sessions/refresh, account linking, Wallet PIN, consent, final summary/confirmation/activation and admin bootstrap. Existing Sanity `legalDocument` has `privacy`/`terms` Portable Text, `approvedForUse`, version/effectiveAt and `sha256:` hash; FastAPI has `privacy_policy`/`terms_of_service`, text SHA-256 and immutable PostgreSQL consents. **Preserve both original Portable Text digest and published UTF-8 digest; never assume they are identical.** Mobile reads the effective text through `GET /api/v1/legal/current`, affirms two unchecked choices and submits exact references via existing consent routes, with no bypass on stale/missing/unapproved/future-effective documents. For user-level consent, **PostgreSQL is authoritative**; do not silently mirror PII into Sanity `userConsent`. Profile avatars remain optional, private, own-profile scoped, separately encrypted from KYC, re-encoded without EXIF, revision-safe and removable. Test wrong actor/tenant, expiry/replay, legal changes during onboarding, photo failures/retry and atomic consent/activation/audit. Run the full suite against **guarded disposable PostgreSQL** and verify Alembic/schema ownership; never migrate the reusable seeded E2E database as a pytest target.

**B. Community & business CRUD.** Finish Foundation/Branch/CBO/Group hierarchy; staff and membership invites, joins, requests, roles, executives, assignments, archive and lifecycle; use existing API routes/services and NativeKit controls. Handle every scoped permission including denied actions, stale revision, last-authorized-admin and membership cleanup. Finish all available role-specific Mobile paths before adding parallel APIs; add only missing capabilities with contract/test first. Backend owner is uvse-api, mobile orchestration is uvse-mobile.

**C. Finance internal ledger & decisions.** Finish quote→confirm→request→approval/decline→journal/receipt→inbox/reconciliation via existing API. Make Mobile Deposit/Send/Withdraw flows actually submit through idempotent signed-in APIs instead of first-step-only demos. Send must search exact recipients by email, username, or account number; show every eligible wallet, let the user select one, then review the fee/total and authenticate. Revalidate exact wallet and scope on quote and submission. Admin lookup is Branch Admin subtree only; retain denials for unsupported Admin roles. Implement the Admin approvals route or direct into a working capability-scoped queue; don't imply actions are allowed when API denies. Test member, executives, CBO/Group, Branch Admin, multi-leg, duplicates, insufficient held funds, concurrency, fee boundary, policy version and wrong scope.

**D. Provider sandbox and Grow.** Complete provider callbacks/status/reversal and B2C only in approved sandbox with bounded funds and operator approval. Implement in-app contribution invitation, enrollment, partial obligations, reminders; MGR order, cycle, escrow two-side authorization, release/refund. Verify real database/worker results and state-machine invariants. Unsupported products remain explicitly unavailable. Never create fictitious success states.

**E. Notifications, audit, support and reports.** Complete action/recipient coverage and audit; in-app + Resend (sandbox), durable workers and suppression; support/dispute case workflow or approved staffed equivalent; role-scoped reports, pagination and exports; recovery/exception runbooks.

**F. MOBILE Client/Admin end-to-end acceptance — WEB DEFERRED.** First demonstrate Sanity-approved legal publication and the complete invite→consent→profile/avatar→KYC(optional)→security→summary→activation workflow for both audiences, including Profile Settings avatar update/remove and current legal version changes. Then complete other mobile operations. Finish the real in-scope Member/Executive Client and Foundation/Branch/CBO/Group Admin journeys through existing NativeKit UI to FastAPI/PostgreSQL, with required permissions, Finance/Community/Grow operations, approval queue, consent, audit, retries and real persisted outcomes. Fix critical mobile errors without redesign. Validate signed release builds on physical devices (not Metro-only screenshots). Keep uvse-web Admin/Client FastAPI BFF and browser parity **deferred** and explicitly non-blocking. Maintain narrowly required Sanity/legal editorial publishing only if mobile consent depends on it. No SurfaceKit web adoption or token refresh unless essential to a mobile runtime dependency.

**G. Mobile release engineering.** Decide secure FastAPI/provider deployment target and owners, DB/Postgres managed storage, backup/PITR and restore, TLS/webhooks, secret manager, CI/build provenance, worker scheduling/alerts, support/on-call, **both** signed Android Client/Admin releases with embedded JS, independent security review and compliance. iOS is deferred unless scope is explicitly changed. Do not use Expo Metro smoke as proof of signed release.

**H. MOBILE-ONLY GO/NO-GO.** Verify all in-scope Android Client/Admin journeys and supported roles; iOS and loans are deferred, while all other approved Finance/Grow work remains in scope. Web parity is explicitly deferred. Collect signed owner approvals, Kenyan legal/custody/escrow/privacy position, provider sandbox funds/treasury confirmation, exact SHA/hash, deployment target and rollback, observability, database restore and security pass. Production remains NO-GO until each mandatory gate is signed and externally validated.

## Interaction and UI constraints

Functional > pretty. Reuse real NativeKit 0.2.0-alpha.8 and existing shared patterns: tabs, cards, native BottomSheets/steppers, OTPInput, password field for PIN only, forms, dialogs, toasts/alerts, loading/empty/error/retry states. Use responsive layouts and accessibility labels, 44-point touch targets, light/dark readable contrast, keyboard/focus and one clear primary action. Do not rewrite NativeKit/SurfaceKit or adopt another UI library. Avoid stub buttons, mock balances, placeholder "success", direct balance changes or uncontrolled optimistic updates.

## Acceptance for each vertical slice

Create a table with: **persona, allowed action, denied action, route, UI, persisted state before/after, audit, inbox/email, idempotency/retry, negative cases, tests, device/browser evidence, repo SHA, blockers and owner**.

Test at minimum:
- Happy path and validation failure.
- Unauthorized, wrong audience, wrong tenant, revoked session, stale revision.
- Duplicate/replayed request, concurrent mutation and network interruption/unknown outcome.
- Journal/holds/accounting invariants and exact fees for money flows.
- Approval actor separation, amount threshold, no implicit destination approval.
- Callback source verification, settlement only once, retry/reversal reconciliation.
- Durable notification and audit event integrity, privacy redaction.
- Mobile device/browser keyboard/accessibility smoke in launch scope.

Tests are **not** acceptance unless run and reported on the exact relevant commit. Repo local tests go green before pushing PR. Hosted CI startup failures require explicit alternative evidence and owner-approved merge policy, not hidden check deletion.

## Source control and execution style

- Use short, descriptive feature branches per owning repo and small reviewable PRs. Each PR includes problem, contract/role matrix, changed files, migrations, test commands/results, evidence, rollback and unresolved gates.
- Implement phases in small vertical increments. A failed check gets diagnosed and repaired before marking the task complete; never skip tests by weakening assertions. Prefer finishing source-backed partially implemented work over generating new parallel architecture.
- Update uvse hub **and** affected repo README/release/status docs after each accepted slice, preserving dated prior evidence and exact version references.
- Respect local machine resources: bounded pytest workers, sequential Gradle/Expo builds, avoid unnecessary dependency-refresh loops and multi-repo parallel native builds.
- Keep logs organized in ignored local evidence directories; never commit secrets or synthetic provider credentials.

## Progress and continuation contract

At the end of each focused task, report:
1. Exact repository, feature branch, HEAD SHA, files changed.
2. Business capability and actor/scope now implemented; what remains disabled.
3. Validation commands, pass/fail counts and precise Postgres/test/browser/device environment.
4. Audit, persistence, privacy and recovery results.
5. PR/merge status, dependencies and next smallest task.
6. Updated status/feature matrix and any human approval needed.

Continue automatically through **safe, clearly scoped mobile-only implementation and tests**, not deferred web/MCP/Starlight/SurfaceKit feature work, until all mobile launch software tasks are complete. Stop only at real human approval, absent credentials, inaccessible provider/production environment, unreviewed migration or another explicit safety boundary. Never claim to complete production deployment, external legal approval or sandbox payouts without actual evidence. Do not wait for generic aesthetic feedback.

## Initial instruction

**CONTINUE NOW from the implemented identifier foundation**: preserve the current API/Mobile feature branches, complete any remaining identifier edge/device acceptance, then resume Client/Admin legal publishing, onboarding, avatar and transfer milestones. Use the existing Phase 0 workspace and activation evidence without repeating it. Keep tests and Android evidence with each vertical; continue other mobile launch gates without Web parity. Do not begin a real-money transaction or scaffold a redundant component library.

> **2 December presentation follow-up.** The current signed Admin and Client cold-started on the physical A16. The isolated signed Client completed provider deposit, withdrawal and full reversal with balanced PostgreSQL journals. Real provider acceptance, remaining role journeys and exact HCode backup restoration remain open. [Current presentation checkpoint](status/2026-12-01-presentation-closeout.md)
