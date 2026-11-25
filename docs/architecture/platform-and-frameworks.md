---
title: Platform and Framework Architecture
description: Role of Next.js, Astro/Starlight, FastAPI, SurfaceKit and NativeKit in the UVSE hub.
---

> **Launch priority updated on 20 November:** the [mobile-only release decision](../readiness/mobile-only-launch-scope-2026-11-20.md) makes Expo Client/Admin + FastAPI critical; Next.js Control Center, Astro docs, Web Admin/Client parity and SurfaceKit host integration are **post-mobile** workstreams. Architectural recommendations below remain future design, not first-release blockers.

> **20 November source audit:** [Architecture and six-source-repository ownership](../status/production-audit-2026-11-20.md) is a dated product snapshot. At the 24 November migration baseline, the separate `uvse` coordination repository was the seventh sibling checkout under `/home/mianni/Projects/unduguvero`. FastAPI owns domain authority; Mobile consumes NativeKit alpha.8; Web's broader parity remains deferred. Reuse existing UI systems and prioritize function and security. The Control Center/Starlight/MCP remain planned and must not displace completing business operations.

# Platform and framework architecture

## Decision and current evidence

The hub architecture remains **proposed**, while the reusable **UVSE SurfaceKit implementation is verified on its own main branch**. Use **Next.js App Router + React + TypeScript** for a heavily interactive, authenticated Control Center; **Astro + Starlight** for searchable versioned documents and training; **FastAPI** for authoritative domain operations; **SurfaceKit** for browser React UI; and **NativeKit** for Expo/React Native. These are **independent repositories**, not a unified Git monorepo.

The SurfaceKit release-candidate acceptance lineage merged at [82f3ee2](https://github.com/unduguvero/uvse-surfacekit/commit/82f3ee2e75019e0969ac6ffa92da9cca422dc51e); latest GitHub main at the [18 November cross-repo audit](../status/workspace-main-audit-2026-11-18.md) is **f13b024** after more commits. The earlier clean Next/Vite and Astro/Starlight fixtures passed locally; affected latest-head tests, immutable package publication, uvse-web/Control Center adoption and a hosted Starlight site are unverified. UVSE production remains **NO-GO**.

## Framework responsibilities

| Concern | Planned or established technology | Ownership |
| --- | --- | --- |
| Authenticated operational Control Center | **Next.js App Router** + server-side BFF | Future uvse/apps/control-center, **not yet scaffolded** |
| Technical docs and training | **Astro/Starlight**, reviewed Markdown/MDX | Source currently uvse/docs; future uvse/apps/docs |
| Component testing/gallery | **Storybook, Vite, Vitest, Playwright** | Existing uvse-surfacekit |
| Business domain and authorization | **FastAPI, SQLAlchemy, PostgreSQL** | Existing uvse-api; never implement domain ledger in hub |
| MCP operation gateway | Dedicated authenticated typed service | Future uvse/services/operations-mcp |
| Evidence and readiness metadata | Separate protected control-plane storage | Proposed; not a substitute for domain database |
| Telemetry aggregation | Independent probes and standards-compatible signals | Proposed adapters and health service |
| Mobile component system | **React Native / Expo / NativeKit** | Existing uvse-mobile / uvse-nativekit |

## Why not Astro for the whole console?

Astro's selective React islands are valuable for documentation and limited interactive examples. This Control Center is expected to handle authenticated workflows, data grids, issue triage, telemetry, sensitive action previews and approval queues. Next.js offers a unified server/BFF and interactive-app model aligned with the existing uvse-web stack. Starlight content still needs private delivery controls; static search indexes and assets are not protected by hiding links.

## Why not Vite for the entire console?

Vite is a valid SPA choice, but a secure operations console requires substantial server-side identity, token isolation and BFF infrastructure. Reusing Next.js avoids duplicating those boundaries. Vite remains ideal for the SurfaceKit gallery and isolated consumer tests.

## SurfaceKit contract — verified library, integration pending

- @uvse/surfacekit exports **61 web components and 12 patterns** with a compiled CSS/ESM distribution and 73 Storybook stories.
- 212/212 component tests, 12/12 clean Next.js/Vite consumer tests, 306/306 Storybook browser/a11y tests, and all five isolated Astro/Starlight checks passed locally on 18 November 2026.
- Astro fixture versions: Astro 7.4.12, @astrojs/react 7.1.9, Starlight 0.43.1, React 19.3.1; includes Starlight Tailwind compatibility, SSR, client hydration, theme tokens and dialog portals.
- Import package export paths and compiled CSS, never internal source. Host apps own routing, auth/session, tenant scope and API data.
- A PermissionGate or disabled control is **visual affordance**, not backend authorization.
- Host apps may supply application tokens and fonts; do not confuse NativeKit React Native components with DOM components.
- Production integration and versioned immutable publication remain gates, not completed steps.

## Conceptual service diagram

    Authorized operator
          |
    Next.js Control Center (planned)
          | \
          |  +--- Evidence / health / readiness storage (planned)
          |
    Scoped operations MCP gateway (planned)
          |
    FastAPI/IAM/domain services (uvse-api)
          |
    Community, wallet, approval and audit persistence

    Reviewed Markdown -> future private Astro/Starlight docs app
    Browser app UI -> UVSE SurfaceKit
    Mobile Admin/Client -> UVSE NativeKit

## Identity, privacy and deployment

Control Center **entry** is limited to authorized platform administrators. That entry role does not grant silent control over CBO/Group business actions. A business write requires its real actor, role, resource scope, consent and fresh backend policy checks. Delegated approval takes place through the legitimate role holder's own UI, without impersonation or TOTP capture by MCP.

Place authentication **before** private docs, static assets, HTML and search indexes. Separate public and private docs builds or use a secured serving path. Protect credentials and screenshots server-side.

## State reconciliation

uvse-api describes an independent FastAPI runtime; uvse-web's older README still claims Django ownership. Treat this as a live migration documentation conflict requiring code, route, session and deployment inspection. **undugufcms is deprecated reference-only** for new implementation. Mobile's README describes finance flows that must be reconciled with actual API contracts and provider-backed acceptance.

## Acceptance

- Server auth and permission tests protect the console and docs delivery.
- All SurfaceKit host integrations have tested SSR/hydration, styling, keyboard/a11y, release version and rollback.
- FastAPI enforces all business and financial authorization.
- Independent deployments keep scopes and credentials separate.
- Health/status claims carry evidence and freshness.

