---
title: Implementation Milestones and Acceptance Plan
description: Sequence hub and ecosystem work safely, recording what has actually passed.
---

# Implementation milestones and acceptance

**As of 18 November 2026:** documentation baseline is being committed to uvse; SurfaceKit foundation and isolated consumer tests are **verified**; hub apps, evidence storage, health service and MCP gateway are **planned**, not implemented.

## Milestone 0 — Baseline inventory and decision records

- [x] Inventory current main refs and README capability claims across uvse, api, web, mobile, NativeKit, SurfaceKit and design tokens in the [status snapshot](../status/current-state-2026-11-18.md).
- [x] Record framework decision and explicit service boundaries.
- [ ] Audit actual deployed API routes, sessions, payments and Django/FastAPI cutover, including contradictory documentation.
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
- [x] Local unit (212), Next/Vite consumers (12), Storybook browser/a11y (306), Astro/Starlight fixture (five checks), build/peers/lockfile/legal verification.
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

