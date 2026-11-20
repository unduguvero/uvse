---
title: Production Readiness Control Center
description: Define auditable gates and decisions across the independent UVSE repositories.
---

> **Binding launch priority:** [Mobile-only Client/Admin scope](mobile-only-launch-scope-2026-11-20.md). The first release does **not** require Web Admin/Client parity, new SurfaceKit consumer adoption, a Control Center, Starlight or MCP. Android launch is primary; iOS requires a deliberate inclusion/acceptance decision. Production NO-GO remains until mobile/backend/provider, legal, security, backup and operations evidence exists.

> **Current six-repo assessment (20 November 2026):** [Production audit](../status/production-audit-2026-11-20.md) and [role/feature matrix](../status/feature-matrix-2026-11-20.md). Release stays **NO-GO**. API's previous 212 passed / 662 skipped checkpoint is superseded for the latest documented local run by **885 PostgreSQL-backed API tests passing**, but this does not close external provider, legal, hosting, backup/restore, security or signed-device gates. NativeKit is **alpha.8**, not the historical alpha.6. Finish approved business/community/finance interactions and errors before cosmetic changes; the Control Center remains a planned service.

# Production Readiness Control Center

**Status:** specification only; no Control Center application or readiness database has been deployed. **Authoritative UVSE production decision: NO-GO** ([uvse-api, 17 November](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md)). The [18 November multi-repo audit](../status/workspace-main-audit-2026-11-18.md) reconfirms unresolved P0 gates; it is not a new release approval.

## Objective

Replace optimistic checklists with release-specific, evidence-backed status across owners, dependencies, scope, actual tests, security approvals and deployments. **Implemented**, **tested**, **verified**, **approved**, **published** and **released** are different facts. Unknown must never be displayed as green.

## Current checked release gates (18 November 2026)

| Gate | Verified or pending state | Boundary |
| --- | --- | --- |
| Legal, custody and privacy | **BLOCKED** | Independent Kenyan policy/legal approval and lifecycle controls missing |
| Hosting, TLS, secrets, database recovery | **BLOCKED** | No named production ownership, tested restore/PITR or approved ingress |
| Daraja / Resend, workers and alerting | **BLOCKED** | No authorized provider sandbox transaction/delivery, callback evidence and operational monitoring |
| Independent security and cross-role finance | **BLOCKED / OPEN** | Audit policies, scoped role denial, support/incident and security signoff pending |
| Guarded API Postgres suite | **NOT VERIFIED in latest scoped checkpoint** | 212 passed/662 skipped with PG URL unset; separate synthetic E2E reads do not replace skipped persistence tests |
| NativeKit Mobile source cutover | **SOURCE_COMPLETE** | Zero old visual imports across 58 routes/2 app modules/16 runtime modules |
| Latest mobile visual/device and signing | **PARTIAL** | Selected current-source Samsung debug screens and web/test checks passed, no settled finance, production-signed builds, full a11y/tablet/iOS |
| SurfaceKit isolated library | **PRIOR ACCEPTANCE PASSED** | 212 unit, 12 consumers, 306 Storybook, five Astro, 89 licenses; newer main `f13b024` needs affected retest, host adoption remains open |
| uvse-web FastAPI integration | **EARLY / OWNERSHIP CONFLICT** | Old Django prose and liveness-only FastAPI bridge |
| Hub apps, health and MCP | **PLANNED** | No implementation/deployment exists in uvse |

## Workstreams and acceptance

| Workstream | Mandatory evidence |
| --- | --- |
| IAM and onboarding | invitations, legal consent, password/TOTP, recovery, sessions, revocation, workspace selection and role isolation |
| Community/organizations | Foundation, Branch, CBO, Group and Member permissions; invitations, memberships and ownership |
| Finance/wallets | KES ledger, fees, withdrawals/transfers, provider callback, reconciliation, cross-tenant security |
| Approvals | executive initiation, one approval by default, amount thresholds, Group->CBO source authority and immutable audit |
| Communications and audit | Resend email, PostgreSQL inbox, outbox workers, retries, delivery outcomes and event logs |
| Mobile Admin/Client | actual NativeKit adoption, accessibility, responsive device QA, light/dark/system, physical acceptance |
| Web/SurfaceKit | package release and host-app integration, role/visual QA; **isolated SurfaceKit consumer testing passed** |
| Control Center and MCP | protected entry, read-only tools, authorized writes and tool/audit boundaries (**not implemented yet**) |
| Health and operations | fresh telemetry, incidents, backups, restore, rollback, release SLOs |
| Knowledge and training | approved manuals, redacted screenshots, private delivery, search indexes |

## Product requirements to validate — not blanket implementation claims

CBO/Group wallets in KES. Eligible internal wallet transfers have 0 KES fee. Withdrawal amounts 0–200 KES free and above 200 use a configurable 2% fee (confirm basis and rounding). Provider abstraction may initially default to M-Pesa. Three executive offices may initiate; one approval sufficient by default, with higher thresholds configurable. An eligible Group Leader may approve a Group-to-CBO source transfer; the destination wallet need not separately approve. Verify against API policies, persistence and real provider results before assigning "verified".

## Status taxonomy

**unknown, planned, in_progress, implemented, pending_verification, verified, approved, release_ready**. Exceptions: **blocked, failed, deferred, superseded, reopened**. Report numerator, denominator and missing evidence separately; never synthesize overall completion from repo existence.

## Gate data model (illustrative)

    gate_id: finance-wallet-reconciliation
    workstream: finance
    owner: TBD
    repository: miannilisso/uvse-api
    environment: staging
    release_candidate: TBD
    status: unknown
    severity_if_failed: release_blocker
    acceptance_criteria:
      - Reconciliation mismatch detection demonstrated
      - Duplicate callbacks idempotent
      - Cross-tenant authorization tests pass
    evidence_refs: []
    verified_by: null
    verified_at: null
    source_commit: null

## Confirmed SurfaceKit gate (component library only)

- Accepted test-lineage commit: 82f3ee2e75019e0969ac6ffa92da9cca422dc51e. Latest GitHub main at audit: **f13b0243a6ded1871bb30a49f1ce987e7c0f28a6** (later Astro-runner test change; do not attribute original local test outputs automatically to this head).
- 61 components, 12 patterns, 73 stories; 212/212 unit, 12/12 Next/Vite consumers, 306/306 Storybook and five Astro/Starlight checks passed in local acceptance.
- Frozen lockfile and 89 production-license policies passed; notices checked.
- GitHub Actions unavailable as gate, and **package publication and host integration remain pending**.

This may mark the **library acceptance** as verified, but not web migration, protected Control Center, immutable publication or UVSE production release.

## Planned dashboards

Source-backed executive summary (unknown, blocked, verified), dependency/workstream explorer, GitHub/API/test evidence, security/approval queue, screenshot/device gallery, deployment/rollback matrix, audit timeline and downloadable decision report.

## Release policy

Use Ready, Conditionally Ready or Not Ready with exact blockers, signoffs and waivers. No release-ready status without required IAM/finance controls, current tested sources, CI or approved alternative local evidence where permitted, device/browser visual checks, backups, rollback, telemetry and actual authorized approvals. Waivers need owner, reason, expiry, authorization and explicit scope; a waiver is not a pass.

## Integration conflict to resolve

uvse-api documents FastAPI-only runtime, while older uvse-web documentation still says Django controls identity. uvse-mobile reports finance workflows whose deployed provider acceptance is not yet established. Audit exact environments, endpoints, receipts, persistence and policy before relying on either document for release readiness.

