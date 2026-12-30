# UVSE Master Implementation Prompt — Control Center, Docs, SurfaceKit & MCP

> **30 December 2026 Android release reconciliation.** Use the [current candidate evidence](release/2026-12-30/00-EXECUTIVE-STATUS.md) for exact API and Mobile sources, staged recovery, signed APKs, current device scope and remaining approvals. The independent marketing site is live on HCode. Public APK links and lead forms remain inactive. Production remains **NO-GO**.

> **This historical master prompt is superseded for current launch.** Use the [mobile-only binding scope](readiness/mobile-only-launch-scope-2026-11-20.md) and [updated Codex prompt](UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md). Do not scaffold Web parity, Control Center, Starlight or MCP before Client/Admin mobile and FastAPI operational completion.

> **Superseded as a Codex starting prompt on 20 November 2026.** Use the [six-repository production Codex prompt](UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md), [updated audit](status/production-audit-2026-11-20.md) and [production execution plan](delivery/production-execution-plan-2026-11-20.md). This original briefing is retained for historical Control Center/MCP design; it predates NativeKit alpha.8 and the newest 885-test PostgreSQL checkpoint.

**Target:** unduguvero/uvse (not the discontinued uvse-docs repository)
**As of:** 18 November 2026  
**Nature:** implementation brief for remaining work; not proof of deployed services. **Status as of the [eight-repository main audit](status/workspace-main-audit-2026-11-18.md): documentation-only checkpoint; NO-GO for UVSE production; no milestone scaffolding started.**

## Mission

Build the **UVSE Engineering, Knowledge & Operations Hub**: a secure, platform-admin-only coordination console with evidence-backed production readiness, issue and opportunity tracking, private screenshots and visual comparison, versioned architecture and training manuals, system health with freshness indicators, and a policy-preserving MCP gateway. Keep the individual API, web, mobile and UI repositories independent.

## Established baseline — do not redo

1. The canonical coordination documentation now belongs under **uvse/docs/**; no Astro website is implied by Markdown alone.
2. UVSE SurfaceKit is **already implemented** in unduguvero/uvse-surfacekit. PR #1 imported the reusable web component foundation; PR #2 added independent Astro/Starlight acceptance, dependency/legal review and tests. Accepted verification-lineage commit **82f3ee2e75019e0969ac6ffa92da9cca422dc51e**; current GitHub main is **f13b0243a6ded1871bb30a49f1ce987e7c0f28a6**, with additional post-merge test changes not rerun as part of this hub audit.
3. Its verified local results include 61 components, 12 patterns, 73 Storybook stories, 212 unit tests, 12 installed Next/Vite tests, 306 Storybook browser/accessibility tests, five Astro/Starlight checks, frozen-lockfile install, 89 production-license approvals and regenerated third-party notices. The user reported these results on 18 November 2026. GitHub Actions was not an acceptance gate because of account-level startup failures.
4. **Not yet completed:** immutable release artifact with digest, actual uvse-web and Control Center host integration, remote CI, Control Center, Starlight documentation app, evidence/health services, MCP gateway, production signoff.
5. The independent FastAPI `uvse-api` has IAM/onboarding, finance/ledger, audit/notifications code but its latest recorded release decision is **NO-GO** and latest scoped test result is **212 passed / 662 skipped** when the guarded Postgres URL is unset. `uvse-mobile` has completed NativeKit alpha.6 source cutover (58 routes, 2 app modules, 16 runtime modules, zero legacy visual imports) and 18 November local test, web-export and selected Samsung current-source QA, **not** production finance/provider/device acceptance. The `uvse-web` README still asserts older Django ownership; reconcile actual runtime before host integration. Read the [full main audit](status/workspace-main-audit-2026-11-18.md). **undugufcms is deprecated historical reference only**.

Read [current-state evidence](status/current-state-2026-11-18.md) and [roadmap](delivery/implementation-roadmap.md) before coding.

## Applications and services to build

1. **apps/control-center:** Next.js App Router, React, TypeScript, versioned @uvse/surfacekit imports; platform-admin entry, scoped server-side BFF, evidence, incidents, reviews, readiness and approvals.
2. **apps/docs:** Astro/Starlight documentation and manuals; consume reviewed Markdown from **docs/** via an explicit ingestion/migration process; authenticated/private delivery, safe search assets and public/private separation.
3. **services/operations-mcp:** narrow, authenticated, typed and audited gateway to approved domain and engineering tools. No raw SQL, shell, unscoped internet, MFA collection or implicit impersonation.
4. **packages/contracts:** versioned typed schemas for evidence, readiness, incidents, opportunities, tool manifests, approvals and retention.
5. **Control-plane stores/adapters:** protected PostgreSQL metadata distinct from domain wallets/ledgers, private immutable evidence objects, observability integrations and GitHub/CI readers.

## Source repositories and ownership

- uvse: hub documentation, future control plane and operations coordination.
- uvse-api: FastAPI, SQLAlchemy/PostgreSQL, invitation-only identity, domain policy, organization, consent, wallets/transactions when verified, audit and approvals.
- uvse-web: Next.js Admin/Client/Studio; verify actual API/auth migration.
- uvse-mobile: Expo Admin and Client; verify physical-device operations.
- uvse-nativekit: native React Native design system, separately released.
- uvse-surfacekit: browser React UI library, **foundation verified**; publish immutable artifact and integrate downstream rather than re-import old source.
- uvse-design-tokens: shared framework-neutral token foundation.
- undugufcms: reference only; do not add Django runtime to new code.

## Framework decisions

Use **Next.js** for dense authenticated Control Center interactions, **Astro/Starlight** for searchable documents, **Vite/Storybook/Vitest/Playwright** for UI package acceptance, **React SurfaceKit** for DOM, and **NativeKit/Expo** for mobile. The Control Center does not own business data, ledger or permission authority. An Astro React island requires explicit client hydration for interactive UI and verified CSS/token/portal behavior. The isolated SurfaceKit Astro fixture passed; that is not yet an approved uvse hosted docs application.

## Functional modules

- Overview: honest per-workstream readiness, unknown vs blocked, evidence freshness and release recommendations.
- Workstreams: community, IAM/onboarding, consent, finance, approvals, notifications, audit, API, web, mobile, NativeKit, SurfaceKit, health and deployment.
- Evidence Studio: redacted/approved screenshot gallery, annotations, before/after, device/theme/build metadata, integrity, retention and issue links.
- Docs and training: versioned Markdown/MDX, role-specific manuals, screenshot approval, publishing controls and export.
- Health and incidents: source-backed liveness/readiness, DB/queues, workers, web/client errors, provider calls, Resend, infrastructure, GitHub/CI with last-observed freshness.
- Improvements: annotate -> dedupe/triage -> human-approved GitHub issue -> PR/tests -> verified retest -> release/manual updates.
- Actions: preview and confirmation with exact actor/resources, policy result, permissions, MFA step-up through trusted UI, idempotency and audit.
- Releases: acceptance gates, evidence pointers, owners, signoffs, exceptions, rollback and exportable readiness report.

## Privacy and authorization invariants

Control Center entry is platform-admin-only; **entry does not grant CBO/Group domain authority**. Every business read/write must retain actual actor, role, organization/tenant, resource scope and backend reauthorization. A role holder can approve a narrowly scoped action in their own authenticated app without being granted console access. **Never solicit or forward passwords, TOTP, Wallet PINs, recovery secrets or raw tokens to MCP tools or prompts.** Require expiring, single-use, exact-argument action-bound proofs with human confirmation. For financial transactions, obey domain state machines and approval thresholds independently of MCP confirmation. Sanitize screenshots, redact logs, audit all privileged operations and keep production/staging isolated.

## Community and financial rules — validate before implementation

Role boundaries include Foundation/Branch/CBO administration, Group Leader and Member. Requirements specify CBO/Group wallets in **KES**, eligible internal transfers at **0 KES**, withdrawals **0–200 KES free** and above 200 a configurable **2%** fee (clarify fee basis), initial provider **M-Pesa**, three equal executive offices able to initiate, one approval normally sufficient with higher thresholds possible, and authorized Group Leader approval for Group-to-CBO source transfers without destination approval. These are **product rules**, not blanket claims of completed end-to-end backend or physical-provider acceptance. Verify against live code, tests and persistence.

## Engineering standards

- Multi-root independent repositories; follow owner-specific version pins, lockfiles and PRs.
- Never fabricate CI, screenshot, payment, observability or manual approval evidence.
- Distinguish planned, implemented, pending verification, verified and released; include SHA/build/environment/test.
- Use private object storage for screenshot originals and a restricted metadata/control-plane store.
- Use accessible responsive navigation, themes, focus controls, explicit progress/success/error/retry states.
- Keep credentials server-side, with CSRF, request scoping, permission denials, audit and rollback checks.
- Maintain required legal notices and version/digest gates for package distribution.

## Planned commands (not yet implemented in uvse)

    make docs-check
    make docs-build
    make workspace-audit
    make mcp-check
    make readiness-check
    make evidence-validate
    make release-report

Add uvse to the multi-root VS Code workspace only after verifying local project paths. Extend code-review-graph to relate code, docs, APIs, permission policies, issues/PRs, tests and readiness gates; graph links cannot confer approval.

## Implementation sequence

1. Reconcile actual API/web/mobile/deployment ownership and audit role/finance tests; confirm private docs hosting and threat model.
2. Scaffold the protected read-only Next.js Control Center and Starlight docs app, ingesting the reviewed docs/ corpus.
3. Publish/pin a stable SurfaceKit package with SHA-256 provenance; integrate into console and web in focused, tested slices.
4. Implement evidence storage, incident/health adapters, issue/review workflows and role training.
5. Add scoped, logged, **read-only** MCP tools first.
6. Add restricted writes only after documented actor/scope/step-up/idempotency policy passes adversarial tests in staging.
7. Verify host app QA, device tests, backups, restore, rollback, compliance/legal and exact release gates.
8. Publish an evidence-backed readiness decision with blockers and missing evidence, rather than optimistic percentages.

## Required deliverables

Current-state repository audit/ADRs, working private apps with auth tests, immutable package artifact, reviewed docs/manual system, evidence/health dashboards, incidents and issues, typed secure MCP registry, staged policy evaluations, full test matrix, deployment/backup/runbooks, and honest release assessment.

**Immediate next milestone:** a secure read-only Control Center and Starlight docs foundation, with actual auth and documentation access verified. Do not rebuild SurfaceKit from scratch.

