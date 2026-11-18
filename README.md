# UVSE — Engineering, Knowledge & Operations Hub

## Workspace main-branch review — 18 November 2026

The [full eight-repository GitHub `main` audit](docs/status/workspace-main-audit-2026-11-18.md) records exact current SHAs, domain ownership, device evidence and release blockers. **Overall UVSE production status is NO-GO** under the [API's release decision](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md). All eight default to `main` remotely; the user's reported local `main` branches have **not** been independently inspected. This is a documentation-only checkpoint: no new Control Center, hosted Starlight, health or MCP app exists yet.

**Updates since the previous snapshot:** API `01531377`; Mobile `f3e8829` (NativeKit source cutover completed and 18 November visual/device QA partially passed); NativeKit `3d18073` (pre-release); SurfaceKit `f13b024` (post-merge commits); Web and Design Tokens remain at their October heads. SurfaceKit's 212/12/306 plus five Astro checks remain valid **for the earlier tested lineage**, not automatically for every new main commit. Mobile's current-source screenshots and tests are not signed-release or Daraja-settlement evidence.

**Repository:** [miannilisso/uvse](https://github.com/miannilisso/uvse)  
**As of:** 18 November 2026 (reviewed across all remote main branches)  
**Status:** **documentation foundation established**; proposed Control Center, Starlight site and Operations MCP are **not yet implemented in this repository**.

The UVSE repository coordinates architecture, cross-repository engineering, evidence, production readiness, operations security and role-specific documentation across the independent **Undugu Vero Social Ecosystem** repositories. It does not replace their Git histories, APIs, web/mobile apps or UI libraries.

## Current verified status

| Area | State | Evidence / limitation |
| --- | --- | --- |
| **Web SurfaceKit** | **Library acceptance verified at earlier tested commit** | [82f3ee2](https://github.com/miannilisso/uvse-surfacekit/commit/82f3ee2e75019e0969ac6ffa92da9cca422dc51e); latest remote main is **f13b024** with later test changes |
| Unit tests | **Passed locally** | **212/212**; contract, lint, typecheck and package build also passed |
| Next.js / Vite installed-tarball consumers | **Passed locally** | **12/12** |
| Storybook browser/accessibility | **Passed locally** | **306/306** |
| Astro / Starlight compatibility | **Passed in isolated fixture** | Five checks: SSR/static output, nonoverlapping sidebar, hydrated React interaction, themes, dialog portal/Escape; Astro 7.4.12 / Starlight 0.43.1 |
| Dependency and legal gates | **Passed locally** | Frozen lockfile, **89 production license records**, third-party notices |
| SurfaceKit distribution | **Not yet released** | Immutable artifact, digest and host-app deployment acceptance are outstanding; GitHub Actions not used as verification gate |
| **UVSE hub apps / MCP / telemetry** | **Planned** | No Control Center, hosted Starlight app, operations gateway or evidence data plane created by these docs |
| Domain API and product apps | **Independent, under development; production NO-GO** | API/finance code and Mobile NativeKit cutover exist, but legal, database, provider, security, workers, latest devices and web FastAPI cutover remain gated |

Results above are user-provided local acceptance and source repository observations from **18 November 2026**, not an assertion of production readiness. See the [full status and source-SHA inventory](docs/status/current-state-2026-11-18.md).

## Documentation

The supplied *UVSE Engineering Operations Documentation Pack* has been revised and placed under **docs/**. This is the **canonical Markdown source** today; the former proposed `apps/docs/src/content/docs/` directory is **not yet an installed Starlight application**.

| Area | Guide |
| --- | --- |
| Overview and complete navigation | [Documentation hub](docs/README.md) |
| Repository readiness and actual evidence | [Current state](docs/status/current-state-2026-11-18.md) |
| All eight repository main-head findings | [Full workspace audit](docs/status/workspace-main-audit-2026-11-18.md) |
| Framework and service boundaries | [Architecture](docs/architecture/platform-and-frameworks.md) |
| Completed SurfaceKit foundation and remaining integration | [SurfaceKit adoption](docs/architecture/surfacekit-migration.md) |
| Multi-root workspace and planned tooling | [Workspace integration](docs/architecture/workspace-integration.md) |
| Evidence and private screenshot lifecycle | [Evidence Studio](docs/evidence/evidence-studio.md) |
| Health and incident workflows | [Observability](docs/operations/health-and-observability.md) |
| Secure scoped read/write gateway | [MCP security](docs/operations/mcp-security.md) |
| Training and documentation governance | [Role manuals](docs/knowledge/training-manuals.md) |
| Issues, visual fixes and opportunities | [Improvement pipeline](docs/delivery/opportunities-and-issues.md) |
| Delivery milestones and risks | [Roadmap](docs/delivery/implementation-roadmap.md) |
| Production release evidence and gates | [Readiness control](docs/readiness/control-center.md) |
| Implementation handoff | [Master prompt](docs/UVSE_MASTER_IMPLEMENTATION_PROMPT.md) |
| Original ZIP path mapping | [File manifest](docs/FILE_MANIFEST.json) |

## Ecosystem repository ownership

- [uvse-api](https://github.com/miannilisso/uvse-api): FastAPI, SQLAlchemy/PostgreSQL, domain IAM, onboarding and server-side authorization.
- [uvse-web](https://github.com/miannilisso/uvse-web): independent Next.js Admin, Client and Sanity Studio. Its existing README contains historical Django statements requiring audit.
- [uvse-mobile](https://github.com/miannilisso/uvse-mobile): Expo Admin and Client, using independent API and NativeKit work.
- [uvse-nativekit](https://github.com/miannilisso/uvse-nativekit): separate React Native UI kit; pre-release gates remain.
- [uvse-surfacekit](https://github.com/miannilisso/uvse-surfacekit): verified React DOM library and Storybook gallery; independently versioned and released.
- [uvse-design-tokens](https://github.com/miannilisso/uvse-design-tokens): framework-neutral token foundation.
- **undugufcms**: deprecated **reference-only** Django code; no new runtime dependencies.

## Planned architecture — not created by these docs

    uvse/
      README.md
      docs/                       # implemented in this repository
      apps/control-center/        # planned authenticated Next.js hub
      apps/docs/                  # planned private Astro/Starlight website
      services/operations-mcp/   # planned typed and secured gateway
      packages/contracts/        # planned control-plane contracts

Use **Next.js** for interactive authenticated operations, **Astro/Starlight** for searchable private documentation, **SurfaceKit** for browser UI, **NativeKit** for mobile, and existing **FastAPI** for business/domain rules and ledgers. Private docs need access controls protecting HTML, search and static assets, not only hidden navigation.

## Security and acceptance rules

- Control Center entry role does **not** override actual Group/CBO/Branch permissions; server-side domain checks remain in uvse-api.
- Finance, consent, approval and audit rules must be verified against live API and persistence, not inferred from a dashboard or a test fixture.
- No passwords, TOTP, recovery keys, wallet PINs, access tokens, raw KYC or unredacted member/financial evidence in Git, prompts, public assets or MCP tool arguments.
- Each implementation claim must carry owner, exact commit, environment, test/provenance, date and outcome.
- Keep **planned / implemented / tested / verified / approved / released** distinct. GitHub PR merge does not mean a feature has shipped to production.

## Next implementation milestone

Scaffold a **protected read-only Next.js Control Center and Astro/Starlight docs app** while preserving this docs/ tree. First reconcile API/mobile finance, role authorization and uvse-web's obsolete Django instructions; then integrate a published, digest-pinned SurfaceKit artifact in focused host-app PRs. Add Evidence Studio/health, then read-only MCP, then tightly authorized write actions after threat modelling and policy tests.

This repository presently has **no package install/build command** for those planned apps. Do not run proposed Make targets as if they already exist.

See [implementation roadmap](docs/delivery/implementation-roadmap.md) and [master prompt](docs/UVSE_MASTER_IMPLEMENTATION_PROMPT.md) for the implementation sequence and exact release gates.

