# UVSE — Engineering, Knowledge & Operations Documentation

**Repository:** miannilisso/uvse  
**Status:** documentation baseline established; Control Center, hosted Starlight application, Evidence Studio, health aggregation and operations MCP remain proposed.  
**Reviewed:** 18 November 2026

This documentation was migrated from the *UVSE Engineering Operations Documentation Pack* and updated against the individual repository READMEs and verified local SurfaceKit acceptance results. It is a source-controlled **plan and status reference**, not a deployed operations console.

**Workspace audit refresh (18 November):** [full eight-repository remote-main audit](status/workspace-main-audit-2026-11-18.md). All eight default to main remotely, local equality has not been verified, and the API's authoritative release decision is **NO-GO**.

## Current verified foundation

- **UVSE SurfaceKit:** reusable @uvse/surfacekit web UI library verified at [82f3ee2](https://github.com/miannilisso/uvse-surfacekit/commit/82f3ee2e75019e0969ac6ffa92da9cca422dc51e); 61 components, 12 patterns, 73 Storybook stories; 212 component tests, 12 Next/Vite consumer tests and 306 Storybook browser/a11y tests passed locally. Five separate Astro 7.4.12 / Starlight 0.43.1 compatibility checks passed, including SSR, hydration, theme, sidebar hit-testing and dialog portals. Strict production-license policy passed for 89 packages and third-party notices were checked. **Not a published immutable package release.** GitHub Actions was unavailable as an acceptance gate.
- **UVSE API:** independent FastAPI with implemented IAM/onboarding and finance/audit/notification domains; its dated go/no-go explicitly blocks production. Latest documented guarded-Postgres-unset check: 212 passed / 662 skipped; skipped persistence cases are not evidence of a pass.
- **UVSE Mobile:** NativeKit alpha.6 source cutover complete (zero legacy imports across 58 routes); current-source HTML parity and Samsung captures show partial progress, while device release approval and physical M-Pesa settlement remain open. Do not mistake repository descriptions for production acceptance.
- **UVSE NativeKit:** independent Expo/React Native design system, with pre-release gates outstanding.
- **UVSE Web:** Next.js Admin/Client/Studio shells; its README still describes Django as authority, which conflicts with the FastAPI-first direction. Audit actual integration before depending on legacy statements.
- **UVSE Design Tokens:** independent internal foundation.
- **This hub:** no Control Center, Starlight app, MCP gateway, evidence database or telemetry service is implemented merely by committing these documents.

For exact source SHAs, distinctions and pending gates, see [Current state and evidence](status/current-state-2026-11-18.md).

## Documentation index

| Topic | File |
| --- | --- |
| Current state, evidence and limitations | [Status snapshot](status/current-state-2026-11-18.md) |
| Remote-main source review for all eight repos | [Full audit and safe local parity check](status/workspace-main-audit-2026-11-18.md) |
| Platform decisions | [Architecture and frameworks](architecture/platform-and-frameworks.md) |
| Completed SurfaceKit foundation and remaining adoption | [SurfaceKit migration](architecture/surfacekit-migration.md) |
| Multi-root workspace, planned Make targets and code graph | [Workspace integration](architecture/workspace-integration.md) |
| Secured MCP gateway | [MCP security](operations/mcp-security.md) |
| Telemetry, health and incidents | [Health and observability](operations/health-and-observability.md) |
| Screenshots and build evidence | [Evidence Studio](evidence/evidence-studio.md) |
| Role-specific manuals and knowledge governance | [Training manuals](knowledge/training-manuals.md) |
| Issue and opportunity intake | [Improvement pipeline](delivery/opportunities-and-issues.md) |
| Release gate policy | [Readiness Control Center](readiness/control-center.md) |
| Implementation sequence | [Roadmap](delivery/implementation-roadmap.md) |
| Detailed handoff brief | [Master implementation prompt](UVSE_MASTER_IMPLEMENTATION_PROMPT.md) |
| Documentation inventory | [File manifest](FILE_MANIFEST.json) |

## Boundaries and conventions

- **Canonical Markdown now lives under docs/**, not apps/docs/src/content/docs. A future Starlight app may consume/reuse these files through an explicit reviewed build or migration. These files do not start a website.
- Keep independent Git repositories, build locks and access credentials isolated. Do not turn the parent UVSE workspace into a monorepo.
- FastAPI owns domain IAM, wallet ledgers, consent, approvals and audit; Next.js and MCP do not override it.
- The deprecated **undugufcms** Django repository is reference-only. Historical prose in uvse-web is not authorization to restore its runtime.
- Source-linked states must distinguish planned, implemented, tested, verified, released and production accepted.
- No credentials, TOTP/recovery secrets, raw financial information, private KYC or unredacted member screenshots in Git, docs, dashboards or prompts.
- Protected documents require access controls before HTML and search artifacts are exposed; static navigation hiding is not security.

## Working with these docs

1. Read the [current-state record](status/current-state-2026-11-18.md) and the relevant source repository.
2. Make focused documentation changes with a dated source/evidence reference and human review.
3. Never turn a feature proposal into a "verified" claim without actual build, test, environment and release evidence.
4. Scaffold applications and services independently under apps/ and services/ **only when authorized**.
5. Keep the [roadmap](delivery/implementation-roadmap.md) synchronized after implementation gates change.

