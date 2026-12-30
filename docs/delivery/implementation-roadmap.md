---
title: Implementation Milestones and Acceptance Plan
description: Sequence hub and ecosystem work safely, recording what has actually passed.
---

> **30 December 2026 Android release reconciliation.** Use the [current candidate evidence](../release/2026-12-30/09-CLOSEOUT-AND-NEXT-GOAL.md) for exact API and Mobile sources, staged recovery, signed APKs, current device scope and remaining approvals. The independent marketing site is live on HCode. Public APK links and lead forms remain inactive. Production remains **NO-GO**.

> **7 December 2026 audit reconciliation:** The initial launch scope is Android Client/Admin, with iOS and lending/loans deferred; all other approved Finance and Grow work remains in scope. The Admin `/approvals` route is present on current Mobile main, correcting the older feature-matrix entry, but source presence is not acceptance. The Africa/Nairobi personal-goal timezone is configured; goal withdrawal/settlement acceptance remains open. Production remains **NO-GO**. This addendum supersedes conflicting older scope/status wording below without rewriting historical evidence.

> **2 December presentation follow-up.** The current signed Admin and Client cold-started on the physical A16. The isolated signed Client completed provider deposit, withdrawal and full reversal with balanced PostgreSQL journals. Real provider acceptance, remaining role journeys and exact HCode backup restoration remain open. [Current presentation checkpoint](../status/2026-12-01-presentation-closeout.md)

> **7 December 2026 implementation closeout.** The [audit action register](../audit/AUDIT_ACTION_REGISTER_2026-12-07.json) and [evidence record](../audit/AUDIT_EVIDENCE_2026-12-07.json) document four merged implementation PRs and one open Mobile PR. Mobile quality CI passed, while both Android CI jobs remain pending. The source changes do not close production signing/provenance, provider, restore, independent-review or physical-device gates; production remains **NO-GO**.

> **9 December 2026 workspace closeout.** The newly registered `uvse-site` is promoted through all three lifecycle branches and verified as a single title-only “Undugu Vero” Next.js/Tailwind scaffold. Its local production build/open and source-bound site CI passed; it remains unhosted and does not add a mobile-launch milestone or gate. Product-readiness gate states and **NO-GO** are unchanged. See the [workspace contract](../workspace/local-orchestration-and-agents.md) and [readiness ledger](../status/readiness-evidence-2026-11-25.json).

> **3 December 2026 repository and evidence review.** [Current reconciliation record](../status/2026-12-03-repository-reconciliation.md) separates exact source/CI results, current hosted metadata, independently checked UVSE APK identity and dated supplied device observations. All 16 launch-gate states, the 97 approved finance decisions and **NO-GO** remain unchanged. Real provider settlement, hosted-backup restore, complete source/artifact binding, remaining genuine role/business journeys and independent release approvals remain open; general Web parity stays deferred.

> **Binding current scope (20 November 2026): MOBILE-ONLY Client/Admin + FastAPI first production release.** See [mobile-only launch decision](../readiness/mobile-only-launch-scope-2026-11-20.md) and [updated execution plan](production-execution-plan-2026-11-20.md). This older roadmap is historical; its Web parity and Control Center milestones are **deferred**, not required for mobile GO/NO-GO. Backend/provider, security, legal, signed device and recoverability gates remain mandatory.

> **New authoritative execution sequence (20 November 2026):** [Phases 0–8 for production completion](production-execution-plan-2026-11-20.md). This older milestone checklist remains for historical traceability. The six application/library repositories plus the `uvse` coordination hub remain independent; the first production release prioritizes API-backed mobile community/finance flows, operational workers, actual provider/device acceptance and legal release gates—not web parity or HTML visual parity. Production decision **NO-GO**.

> **25 November workspace closeout:** Seven migration PRs are merged, local branches are synchronized with `origin/main`, and the workspace configuration, agent/skill and GitHub wrapper updates, graph freshness, read-only E2E inspection, toolchain checks, local/hosted verification, Client/Admin APK builds and no-wipe emulator smoke are recorded in the [workspace migration report](../reports/workspace-migration-completion-2026-11-24.md). Web backend documentation names FastAPI as authority while Web Admin/Client flows remain deferred; the preserved E2E database is read-only. This closes workspace preparation only; it does not close a product milestone or change mobile-only scope or production **NO-GO**.

> **25 November readiness baseline:** The [structured evidence ledger](../status/readiness-evidence-2026-11-25.json) now tracks 16 required mobile launch gates with exact source SHAs, cited evidence and remaining proof. None is production-released. Pending, blocked and unverified work stays open; Web parity and hub/library work remain deferred. Workspace migration and database-preservation evidence do not close a product gate. Use `make readiness-report` to review the current ledger; a successful render is not a readiness decision.

> **21 November 2026 progress:** The current KYC slice has typed National ID/passport values, encrypted image/PDF document sets, an optional paired KRA PIN/certificate with manual official-checker review, and an authorized Sanity Studio proxy. The guarded-disposable-PostgreSQL API suite passed 955 tests with zero skips; Mobile's 12 Turbo tasks cover Zod runtime validation across auth/onboarding, profiles, KYC and finance; Studio proxy/lint/typecheck/build checks passed. Current Samsung captures verify Welcome, sign-in forms and invitation Step 1 for Client/Admin, with no credentials, KYC submission or reviewer decision. KYC owner upload/reviewer decisions and remaining physical onboarding acceptance stay open. See the [current execution evidence](production-execution-plan-2026-11-20.md). The roadmap does not mark onboarding or production complete.

# Implementation milestones and acceptance

**18 November 2026 workspace audit:** All eight GitHub remote `main` heads and their current source-owned readiness documents were reviewed in the [full main-branch audit](../status/workspace-main-audit-2026-11-18.md). **UVSE production decision is NO-GO.** NativeKit Mobile source cutover is complete and current-source device/UI evidence progressed, but full release QA remains open. SurfaceKit's original accepted isolated tests passed, while latest remote main has newer test changes. Hub apps, evidence storage, health service and MCP gateway are **planned**. **No new implementation milestone has started.**

## Milestone 0 — Baseline inventory and decision records

- [x] Review current GitHub main heads and source-owned status for all eight repos, including deprecated Django, in the [audit](../status/workspace-main-audit-2026-11-18.md).
- [ ] Validate clean local main and remote parity on the user's workstation; remote GitHub alone does not prove this.
- [x] Record framework decision and explicit service boundaries.
- [ ] Reconcile the API's finance implementation with its stale README; run guarded PostgreSQL persistence tests (latest scoped checkpoint 212 passed/662 skipped) and confirm live provider/worker evidence.
- [x] Reconcile uvse-web's active backend ownership documentation to FastAPI and confirm Admin/Client business flows remain deferred.
- [ ] Audit deployed Web routes, sessions and payments before any future Web launch or live routing; this is not a mobile-release blocker under the current mobile-only scope.
- [ ] Decide private-doc audience, hosting, storage and data-retention policy.
- [ ] Validate current role, consent, wallet and MFA requirements against tests.

**Exit:** dated evidence-led architecture snapshot with unknowns separately listed. Not yet fully exited.

## Milestone 1 — Documentation and web UI foundation

- [x] Establish reviewed source Markdown hierarchy in uvse/docs/.
- [ ] Scaffold Next.js Control Center and Starlight docs app.
- [ ] Connect platform-admin-only auth, safe BFF, private document delivery and policies.
- [ ] Implement evidence/readiness contracts and docs navigation/search.
- [ ] Establish docs link checks, accessibility tests and repeatable build gates.

**Exit:** protected working read-only console and searchable docs; **not achieved**.

## Milestone 2 — SurfaceKit adoption

- [x] Import the reviewed web component source and preserve licensing.
- [x] Rename @uvse/surfacekit and verify exports, 61 components, 12 patterns and 73 stories.
- [x] Earlier accepted local unit (212), Next/Vite consumers (12), Storybook browser/a11y (306), Astro/Starlight fixture (five checks), build/lockfile/legal (89 packages) verification.
- [ ] Retest affected SurfaceKit checks at current remote main `f13b024`, which contains additional post-merge changes.
- [ ] Publish an immutable artifact with digest and release notes.
- [ ] Integrate actual uvse-web apps and new Control Center with role-specific functional/visual tests.
- [ ] Define reliable remote CI / provenance and rollback gate.

**Exit:** reusable library verified in isolation; **downstream adoption incomplete**.

## Milestone 3 — Evidence, health and documentation pipeline

- [ ] Protected media storage, metadata, annotations, versioned before/after, retention and redaction.
- [ ] Health inventory with freshness/unknown states and incident management.
- [ ] Manual authoring from approved, verified screenshots.
- [ ] Approved visual issue intake and GitHub issue/PR linkage.

**Exit:** screenshot to issue to PR to verified retest to docs is demonstrable.

## Milestone 4 — Read-only MCP and readiness

- [ ] Narrow authenticated tool registry and repo/health/evidence/readiness read tools.
- [ ] Scope, cross-tenant, redaction, prompt-injection and audit tests.
- [ ] Release gates and source-linked reports with provenance.

**Exit:** safe platform-only read console, no privileged mutations.

## Milestone 5 — Controlled writes and delegated role authority

- [ ] Typed previews, exact argument hashes, one-use proof, expiry and idempotency.
- [ ] API-side domain reauthorization, approval state machine and append-only audit.
- [ ] Role-holder approvals in their own UI, never password/TOTP forwarding.
- [ ] Production privileged actions subject to separate explicit approvals and testing.

**Exit:** approved staging writes with threat model, not production autonomy.

## Milestone 6 — Production hardening, training and releases

- [ ] Backups/restore, health/SLOs, rollback, threat mitigation and signoffs.
- [ ] Physical-device, web, finance/provider and cross-tenant acceptance.
- [ ] Approved role manuals, private/public publishing boundaries and release reporting.
- [ ] Controlled production deployment and post-release verification.

**Exit:** actual auditable release without unknown mandatory security/financial gates.

## Dependencies and risks

Sequence: baseline -> protected docs/console + package consumers -> evidence/health -> read-only MCP -> restricted writes -> production. SurfaceKit component-library work has progressed ahead of hub scaffolding; do not reverse its completed status.

Active risks: stale Django integration notes, unclear deployed finance state, unverified host UI parity, private Starlight static-content leakage, insecure screenshots, insufficient freshness in health dashboards, unauthorized MCP role escalation, missing immutable package release and unavailable GitHub Actions verification. Mark each risk with owner and evidence before release.

