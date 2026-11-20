# UVSE production completion — execution and acceptance plan

**First production release is MOBILE-ONLY: both Expo Client/Admin applications, FastAPI and essential provider/operations/legal services.** [Binding scope and gate ledger](../readiness/mobile-only-launch-scope-2026-11-20.md). **Web Admin/Client parity, Control Center, hosted Starlight and SurfaceKit consumer adoption are deferred**; no release gate should require those unrelated deliverables.

**Baseline:** [20 November six-repo audit](../status/production-audit-2026-11-20.md) and [role/feature matrix](../status/feature-matrix-2026-11-20.md). **Production decision is NO-GO** until separately signed off. Implementation priority: **correct, secure, accessible, usable workflows with existing NativeKit and SurfaceKit**; cosmetic redesign and HTML screenshot parity are non-goals.

## Nonnegotiable execution rules

- Six active source repos remain independent: uvse-api, uvse-design-tokens, uvse-mobile, uvse-nativekit, uvse-surfacekit, uvse-web. The separate uvse docs repo should be cloned into its own seventh sibling path when needed; it was not present locally at audit. Never include old generic surfacekit or undugufcms as active workspace roots.
- Every checkout is reported on main. Codex must read actual local status and compare local/remote SHAs before changing anything. Preserve dirty/untracked work; use a **fresh short-lived feature branch per repo/task**, not commits directly to main or cross-repo speculative mega-merges.
- Audit all endpoints/SQL migrations/OpenAPI/UI journeys before implementing. Prefer completing existing partial flows over creating parallel modules. Do not introduce Django runtime.
- No production provider transfers/payouts, credential changes, KYC uploads, deletes, destructive DB changes, admin bootstrap or migrations on unapproved targets. Disposable Postgres and fake providers are permitted with exact guardrails; live sandbox provider sessions need explicit operator/scope approval.
- Real authority belongs to FastAPI and server-owned state; React/Next.js/Expo presentation must remain capability-gated and never authorize based only on visibility or local tokens.
- Tests/evidence before reporting success. Record exact SHA, command, environment, DB target, fixture, observed results, reviewer and outstanding failures. Never equate source-complete, unit-test passing, mobile debug screens, provider sandbox and production acceptance.

## Phase 0 — local topology and tooling baseline (required first)

**Outcome:** six clean or explicitly documented source roots, an optional newly cloned uvse hub, reproducible per-repo commands and evidence collection without touching business state.

1. Inspect sibling folders, Git status, upstream tracking, branch/main divergence, ignored local files, package pin, AGENTS, existing skills, root Makefile, VS Code multi-root workspace and code-review-graph install/index. Record SHA/status for each root; never reset.
2. If uvse missing, clone **miannilisso/uvse** as a sibling without altering existing roots. Use its docs as baseline and reconcile with actual local source if ahead of GitHub.
3. Update parent **undugu-vero.code-workspace** to include six active repos and optional uvse; retain user launch settings and extensions. Do not add retired repos.
4. Update or introduce parent Makefile as **orchestrator only** (status, plan, graph, lint/typecheck/tests targeted per repo); never share one pnpm lock or uv environment across repos. Discover existing targets before appending. Add dry-run/help and explicit environment guards for dangerous commands.
5. Update root AGENTS.md with ownership/secret/redaction/database/approval rules and skill pointers. Preserve repo AGENTS.md, including auto-generated Turborepo blocks. Add small focused skills for source-auditing, finance safety, API-contract compatibility, native-device acceptance, web-BFF security and release readiness.
6. Integrate **code-review-graph** using detected installed commands, initially graph update and read-only impact analysis. Validate graph sources/edges, mark stale graph states, and avoid hook-driven repository mutations until proven safe.
7. Run safe baseline checks per pinned toolchain; API guarded disposable Postgres must be exact authorized environment; do not borrow the reusable uvse_e2e fixture for destructive pytest.

**Exit:** workspace bootstrap is reproducible and reversible; local-main/report SHA matrix and graph freshness evidence exist; no secret leaks or destructive actions.

## Phase 1 — authoritative API contracts, legal publishing, onboarding media and security foundation

**Binding implementation requirements:** [Sanity legal consent and avatar specification](../readiness/mobile-onboarding-consent-avatar-2026-11-20.md). Complete this launch-critical vertical **before** prioritizing broad community or finance UI scope. Existing API contract and Sanity legal document formats must be reconciled rather than replaced.

**Outcome:** exact current OpenAPI and role/tenant policy matrix, guarded database coverage and sound identity workflows.

- Audit active route definitions, domain catalog semantics, migration head 0045+, generated mobile contracts, wrong-scope and race tests. Reconcile API README and source progress without overstating provider readiness.
- Validate the complete **Client/Admin onboarding** chain: invitation binding, approved Sanity Privacy/Terms → exact FastAPI effective publication → distinct affirmative consent and immutable PostgreSQL receipts → profile with optional private avatar → optional KYC → TOTP/recovery/PIN → safe summary/version confirmation → atomic activation; plus password reset, lost-factor manual review, audience isolation, one-use refresh/session revocation and bootstrap. Test no account enumeration, stale legal/hash acceptance, replay, expiry, lockout or secret leakage.
- Implement controlled Sanity Portable Text export/conversion and operator publication. Preserve both Sanity origin and FastAPI published-body hashes; never assume the hashes match. Reject unapproved/future-effective drafts; require legal signoff before any real document becomes effective.
- Implement secure **own-avatar** API/media storage distinct from KYC, server image decode/re-encode/EXIF removal, private render, owner/revision/replace/remove/audit, body and pixel limits and an optional onboarding gate; regenerate OpenAPI/client contracts and add authorization/race/malicious-image tests.
- For Foundation/Branch/CBO/Group/Member and executive appointments, define **operation → actor → scope → resource → preconditions → revision → audit/notification → denial** matrix. Inspect current memberships, move/archive, staff permissions and approval constraints before extending APIs.
- Run source checks: uv lock --check, Ruff check/format, mypy, Pyright, architecture, Alembic upgrade/check on guarded disposable target, full pytest with its Postgres tests enabled. The latest reported 885-test Postgres run is evidence of a prior checkpoint, not a substitute for rerunning after new changes.
- Add contract drift checks and negative HTTP/integration tests that assert actual persistent state, not mocked response shape alone.

**Exit:** role/tenant contract is reviewed, persistence suite passes, migration upgrade/downgrade strategy is documented, secrets never leave privileged memory/log boundaries.

## Phase 2 — end-to-end community and organization operations

**Outcome:** authorized CRUD/lifecycle operations and staff/member invitations function through API and Mobile, then Web where included in release.

- Complete hierarchical Foundation → Branch → CBO → Group create/list/update/archive/restore as **allowed by policy**; ensure authorized scope on list, search, pagination and mutations.
- Staff, roles, executive appointment, invite/resend/revoke, member join/request/accept/decline, membership activate/deactivate and placement/review cases. Protect last-admin, simultaneous updates and move/archival constraints.
- Use existing Mobile NativeKit screens and BottomSheets; do not rebuild components. Each mutation needs confirmation, form validation, idempotency where appropriate, pending/committed/failed states, server errors and audit visibility.
- Write role-positive + role-negative + wrong-tenant + stale-revision + repeated-request tests for every exposed operation. Test durable notification targeting.

**Exit:** Foundation/Branch/CBO/Group/Member cases pass a documented role matrix with PostgreSQL-backed effects and no privilege bypass.

## Phase 3 — full financial ledger, transfers, approvals and reconciliation

**Outcome:** exact KES internal money movement is fully working and safe in disposable/staging without depending on real provider payouts.

- Preserve immutable balanced ledger/journal, holds, atomic transaction boundaries, idempotency, references and quote-policy version. Never write wallet balances directly from UI or separate a balance update from audit.
- Validate 0 KES fees for eligible internal transfers; configurable withdrawal policy (0–200 KES free; above use approved 2% rule—confirm boundary, fee basis and rounding); do not hardcode new business decisions.
- Complete Member, eligible executive, Branch Admin and permitted Group/CBO source-side operations with validated role/organization/scope. Model Chairperson/Secretary/Treasurer as equal offices for initiation, with source-side approvals and amount thresholds decided by versioned server policy. Destination has no invented approval step for eligible internal transfer.
- Finish Mobile Deposit/Send/Withdraw multi-step submission rather than first-step-only sheets. Admin approvals route must be actionable **for genuinely authorized operations**; distinguish approvals, declines, dispute and reconciliation states.
- Tests: 1/multi-leg/split transfers, exact sum preservation, insufficient funds/held funds, cancelled/expired quotes, duplicates/concurrent posting, mismatched recipients, wrong organization, revoked actor, policy changes, approval quorum, retry and audit/inbox/outbox.

**Exit:** finance request through final ledger state works with source-owner signoffs on **disposable PostgreSQL**, and all failure modes remain financially consistent. This is not provider or production acceptance.

## Phase 4 — provider rails, lifecycle, Grow and obligations

**Outcome:** deposit/withdrawal/provider, contribution and MGR workflows have complete states, operational workers and approved external sandbox proof.

- Exercise M-Pesa STK creation, callback correlation, one-time credit after a matched success, timeout/unknown/late callback, status query, duplicate/signed callback defense, reversal, failure and reconciliation. B2C needs controlled treasury/float model, authorized payout, settlement confirmation and denied retry.
- **No live provider action without explicit bounded sandbox/prod operator approval.** Use fakes and recorded fixtures for automated tests first. Keep hard deny on unconfigured production rails.
- Contributions: opt-in invitation, approval, assigned obligation, partial payment, cancellation/reassignment where policy permits, reminders only for active approved subscribers with unpaid balance; test scheduler, queues, retries and suppression.
- Grow: goal, escrow, MGR participant order, cycle and release/refund with separate Branch custodian and organization approver if required by current policy. Investments/loans/fixed deposits and any unsupported product must stay unavailable, with no misleading success.
- Reconcile every provider event to ledger, recipient/fees/audit and idempotent state; alert and runbook for ambiguous settlement.

**Exit:** external sandbox proofs and reconciled ledger verified by an authorized operator; no production funds exposed.

## Phase 5 — notifications, audit, support and reports

**Outcome:** every privileged mutation is observable and resolvable.

- Complete audit event and recipient/channel catalog; cover dynamic writers and event-to-inbox/outbox mapping, redaction, email preference/required notice, signature verification, replay protection, bounce/complaint suppression.
- Run bounded workers (outbox, contribution schedule/reminders, reconciliation, withdrawal expiry/status) with durable leases, idempotency, visibility, dead letters, alerts and restart recovery.
- Provide minimal operational Support/case intake for disputed transfers, failed payout, identity recovery, privacy deletion requests and customer contact, or approved staffed external process documented in UI and runbooks.
- Provide scoped search/filter/pagination, receipts, audit timelines and finance/organization reports; no cross-tenant raw export or silent PII exposure.

**Exit:** audited request→decision→delivery→support/reconciliation chain is testable; production monitoring remains separately gated.

## Phase 6 — mobile Client/Admin end-to-end launch acceptance; Web deferred

**Outcome:** both Expo applications complete their **approved mobile-launch scope** with FastAPI-backed data, real permissions, durable mutations and accessible screens. **There is no requirement to implement Web Admin or Client parity for mobile-only go-live.**

- Complete screen-to-API-to-PostgreSQL acceptance for Member, executive appointment, Foundation Admin, Branch Admin, CBO Admin and Group Leader scenarios **as authorized by current policies**. Include **current Sanity legal reading/consent and stale-version reconsent, optional avatar gallery/camera/preview/replace/remove during onboarding and Profile Settings**, lost-factor recovery, optional KYC, onboarding/security/summary, organization operations, invitations, real approval queue, Finance, supported Grow, audit and inbox.
- Use existing NativeKit alpha.8 components and working screen patterns; fix essential errors, navigation, feedback, accessibility and layout without starting a broad visual redesign.
- Test Android with actual Client/Admin release bundles, authorized synthetic personas, financial journals and wrong-role/tenant/replay negative cases. Isolated component tests and Metro debug screenshots do **not** close this phase.
- Preserve legal-content publishing functionality needed for correct mobile consent if Sanity Studio is still the authoritative editorial source. Treat this as a **narrow operational dependency**, not permission to build web apps.
- Leave uvse-web Admin/Client shells, full SurfaceKit host adoption and broad Design Tokens migration for a **separately approved post-mobile milestone**. If an actual essential API/web dependency is discovered, document and implement only that narrowly scoped dependency.

**Exit:** all **mobile** in-scope user and administrator workflows reach a persisted, correctly authorized and audited outcome; missing Web app UI is **not** a blocker.

## Phase 7 — deployment, reliability, device and independent security

**Outcome:** reproducible staging with secure deployment and operational recovery.

- Production target and owners, secrets manager, private network, TLS ingress and webhook strategy, independent Postgres migration vs runtime identities, backups/PITR, restore rehearsal, queue/scheduler lifecycle, SLOs/logs/alerts/on-call.
- Build signed Android release artifacts (and iOS if in scope), run Samsung plus a tablet/other-device/responsive QA, TalkBack/dynamic type/reduced-motion/keyboard, install-and-run **embedded JS** rather than only Metro debug.
- Independent security review: IAM, multi-tenant isolation, consent/KYC/privacy retention, crypto, provider signatures, request smuggling/CSRF/CORS, IDOR, SQL injection, PII leakage, supply chain and resilience.
- Dependency license, SBOM, secret scanning, artifact checksums, rollbacks, database migrations/recovery, incident drills, idempotent deployment; restore and track CI or approved equivalent gate with evidence.

**Exit:** mobile Client/Admin staging parity, threat-model findings resolved, operations team can recover a failed rollout. No Web Admin/Client parity signoff is required.

## Phase 8 — compliance and controlled go-live

**Outcome:** explicit go/no-go decision and controlled release.

- Written Kenyan legal/regulatory/custody/pooled-funds/escrow/privacy and fee review; provider onboarding and fund-source/float authority; approved data retention and complaints procedure.
- Reconcile **mobile-only** release scope by Client/Admin role and workflow, Android/iOS inclusion, issue severity, provider sandbox evidence, production environment and approved signed mobile artifact SHA/digests, rollback, audit/notification readiness and signoffs. Explicitly defer web parity.
- Named Product, Finance Ops, Legal, Security, Operations and Release owners approve their actual gates. Unknown/unassigned P0 = NO-GO.
- Enable production rails in bounded steps, least privilege and amount limits only after explicit approvals, with rollback and measured smoke/monitoring.

**Exit:** **GO only when recorded by responsible humans**, not because Codex completed code.

## Milestone discipline

Codex should work **one vertical feature at a time**, create tests first, implement the smallest change in owning repo, run local acceptance, commit and push reviewed feature branch, update source and uvse hub docs with exact proof, and request merge/release decision only after objective gates. Maintain a machine-readable evidence ledger with fields gate, repo, sha, environment, owner, status, evidence URI, command, output digest, observed_at, approved_by, expires_at. No fabricated screenshots, pass counts or production credentials.

**Immediate first action for Codex:** Phase 0 local workspace inventory, then Phase 1 API reconciliation, followed by Client/Admin mobile vertical acceptance. No web UI milestone before mobile launch. Do not start Phase 7/8 or live money movement before their prerequisites.
