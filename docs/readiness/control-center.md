---
title: Production Readiness Control Center
description: Define auditable gates and decisions across the independent UVSE repositories.
---

# Production Readiness Control Center

**Status:** specification only; no Control Center application or readiness database has been deployed by this documentation work.

## Objective

Replace optimistic checklists with release-specific, evidence-backed status across owners, dependencies, scope, actual tests, security approvals and deployments. **Implemented**, **tested**, **verified**, **approved**, **published** and **released** are different facts. Unknown must never be displayed as green.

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

- Main commit: 82f3ee2e75019e0969ac6ffa92da9cca422dc51e.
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

