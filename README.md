# UVSE — Undugu Vero Engineering & Production Completion

> **KYC implementation update (21 November 2026):** National ID and passport submissions require their matching number and document evidence. KRA PIN and certificate are **optional as a pair for either route**; neither is accepted, either one alone is rejected, and both require an authorized reviewer to manually check the official KRA PIN Checker. The API (`4746f4c`), Client/Admin mobile (`c8ce07c`) and scoped Studio review (`86cff35`) implementations are merged and pushed to their respective `main` branches. API tests passed 955/955 with guarded disposable PostgreSQL; Mobile and Studio checks passed. Current Samsung Client/Admin captures show Welcome, sign-in forms and invitation Step 1 only; no credentials, KYC upload or reviewer decision was performed in this pass. KYC physical upload/review and independent security acceptance remain open. [Detailed specification](docs/readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md). Private documents must never go to ordinary Sanity assets.

> **KYC evidence boundary:** [National ID and passport camera/gallery/PDF requirements](docs/readiness/kyc-national-id-passport-upload-2026-11-20.md). National ID accepts two side images, one PDF with both sides or two side-labeled PDFs; passport accepts one image/PDF. The current implementation uses encrypted FastAPI storage and a scoped Sanity Studio proxy; ordinary Sanity assets are not used. Verify denied access, revocation and audit behavior before acceptance.

**Launch priority (20 November 2026): MOBILE-ONLY Client and Admin apps. Production NO-GO.** This repository is the **documentation and engineering coordination hub**, not a deployed Control Center, Starlight site or MCP gateway. The seven product repositories remain independent checkouts under the product workspace. The objective is to complete **approved Client/Admin mobile business, community, finance, security and operational workflows** backed by FastAPI; use existing NativeKit, and defer web Admin/Client parity, SurfaceKit host adoption, new Control Center and Starlight until after the mobile launch unless strictly required for backend/legal operations.

**Onboarding is launch-critical:** both Client/Admin require full invitation → Sanity-approved Privacy/Terms via FastAPI → explicit PostgreSQL consent → profile with **optional avatar upload** → optional KYC → TOTP/recovery/PIN → summary confirmation → activated session. See [Sanity consent + avatar specification](docs/readiness/mobile-onboarding-consent-avatar-2026-11-20.md). This integration is **not yet accepted end-to-end**.

**Binding launch scope:** [Mobile-only Client/Admin release definition](docs/readiness/mobile-only-launch-scope-2026-11-20.md). Android is the immediate acceptance path; iOS must be accepted on-device if included, or explicitly excluded by release owner. Sanity/legal publishing may remain a narrow operational dependency; the web app is not a launch deliverable.

## The seven product-workspace repositories

| Repository | Reference SHA | Responsibility and status |
| --- | --- | --- |
| [uvse-api](https://github.com/unduguvero/uvse-api) | [3b143ca](https://github.com/unduguvero/uvse-api/commit/3b143ca876eae31e8f7150bfaca68989a565c82b) | FastAPI domain ownership: IAM, organizations/community, KES ledger, finance, contributions/MGR, audit and notifications. Source implemented; production gates open. |
| [uvse-design-tokens](https://github.com/unduguvero/uvse-design-tokens) | [34bc989](https://github.com/unduguvero/uvse-design-tokens/commit/34bc989be190ee19b5ecb4434fa9f0d6a5c767ee) | Independent token foundation; **non-blocking** unless current NativeKit/Expo dependencies require an update. |
| [uvse-mobile](https://github.com/unduguvero/uvse-mobile) | [1fc962a](https://github.com/unduguvero/uvse-mobile/commit/1fc962af9d4edbe34c3dd27d9e951ca12364a957) | Expo Client/Admin using NativeKit alpha.8 and FastAPI contracts; improved auth, account forms, Community, Finance and Grow. |
| [uvse-nativekit](https://github.com/unduguvero/uvse-nativekit) | [840490d](https://github.com/unduguvero/uvse-nativekit/commit/840490d1d77f6966e6cfbf1694c1058c05332889) | React Native UI patterns, immutable local alpha.8 artifact, pre-release. |
| [uvse-surfacekit](https://github.com/unduguvero/uvse-surfacekit) | [f13b024](https://github.com/unduguvero/uvse-surfacekit/commit/f13b0243a6ded1871bb30a49f1ce987e7c0f28a6) | React DOM UI library, maintained independently; **web consumer adoption deferred, not a mobile go-live gate**. |
| [uvse-web](https://github.com/unduguvero/uvse-web) | [204114a](https://github.com/unduguvero/uvse-web/commit/204114a6d9f9d3bedbe1578041f7ecdff419fac6) | **Deferred from mobile launch**: Next.js Admin/Client shells; retain only any essential legal/Sanity publishing operations, if required. |
| [uvse](https://github.com/unduguvero/uvse) | [6965c56](https://github.com/unduguvero/uvse/commit/6965c56b33cc925733330c4af2f25f112d7f85a1) | 24 November migration base for the independent documentation and engineering coordination hub; not a deployed application or service. |

The six application and library rows retain their 20 November audit SHAs for historical context. The `uvse` row records its 24 November migration base. Retired generic `surfacekit` and deprecated `undugufcms` are not workspace roots.

The separate eighth repository, [`unduguvero-workspace`](https://github.com/unduguvero/unduguvero-workspace), owns the parent workspace configuration, orchestration, restoration, audit, synchronization and graph governance. It is a sibling of the product workspace, not a product folder or monorepo. Product documentation, implementation planning and release readiness remain owned here.

## Fresh evidence vs release status

- [20 Nov Mobile status](https://github.com/unduguvero/uvse-mobile/blob/main/docs/nativekit-migration/MIGRATION_STATUS.md) reports **885 API tests passed with a guarded disposable PostgreSQL target**, Alembic upgrade/check passed, Mobile Client 119/Admin 109/runtime 67/API client 71/auth 64/contracts 4 and 22 boundary test checks in separately reported groups, plus Expo web builds and selected Samsung debug auth/form screens.
- **NativeKit alpha.8** is checksum-pinned locally; older alpha.6 notes in historical source docs are superseded. No real finance/provider mutation was submitted in that device evidence. HTML screenshot parity was deferred on 20 November.
- **SurfaceKit** earlier reported **212/212** component, **12/12** Next/Vite consumer, **306/306** Storybook browser/a11y, five Astro/Starlight checks, and 89 production-license records; these were not a fresh suite re-run on all later main commits.
- **uvse-api's authoritative production decision is still NO-GO**: legal/custody/privacy, Daraja/Resend, production hosting/TLS/secrets, backup/PITR/restore, workers/on-call/support, independent security and signed device acceptance are open. Code and local PG test success do not close these external gates.

## Current documents and implementation handoff

| Document | Purpose |
| --- | --- |
| [Full onboarding, Sanity legal consent and profile avatars](docs/readiness/mobile-onboarding-consent-avatar-2026-11-20.md) | **Mandatory mobile launch criteria**: trusted legal sync, exact consent evidence, optional private avatar |
| [Mobile-only launch scope and release gates](docs/readiness/mobile-only-launch-scope-2026-11-20.md) | **Binding first-release boundary**: Client+Admin mobile, FastAPI and operations, deferred web |
| [20 November source audit](docs/status/production-audit-2026-11-20.md) | Historical code ownership, source-based progress and production blockers |
| [Role × feature matrix](docs/status/feature-matrix-2026-11-20.md) | Identity, organization, community, wallet, approval, provider, Grow, audit, notifications and web gaps |
| [Production execution plan](docs/delivery/production-execution-plan-2026-11-20.md) | Ordered phases 0–8, safe acceptance gates and release ownership |
| [Codex master implementation prompt](docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md) | Copy/use locally in Codex to start with actual workspace/graph/tooling audit and implement vertical features |
| [Root workspace tooling guidance](docs/workspace/local-orchestration-and-agents.md) | Makefile, VS Code workspace, code-review-graph, AGENTS and skill design |
| [Workspace management](https://github.com/unduguvero/unduguvero-workspace) | Canonical parent files, workspace commands, restoration and repository governance |
| [Workspace tooling ownership](docs/workspace/workspace-management-ownership-2026-11-26.md) | Ownership boundaries and preserved UVSE documentation/readiness responsibilities |
| [UVSE agent skills](.agents/skills/) | Product-domain, financial safety and production gate playbooks; shareable workspace skills are owned by the management repository |
| [Readiness Control Center requirements](docs/readiness/control-center.md) | Designed dashboard/release evidence, not currently deployed |
| [Original docs index](docs/README.md) | Architecture, MCP, training, knowledge, evidence and historical snapshots |

## Workspace location

The product workspace parent contains seven separate Git repositories and the existing shared `_local` symlink. The management checkout is its sibling. Migration and toolchain cleanup operate on these checkouts; do not clone, reset or recreate them.

Run `make workspace-doctor`, `make auth-check`, and `make workspace-config-check` from the workspace root to verify local pins, the dedicated GitHub identity, and parent/config-manifest parity. Canonical parent files and their single allowlist live in the sibling `unduguvero-workspace` repository. The `docs-check` and `readiness-report` implementations and evidence remain in this repository.

## Engineering and safety boundaries

- **uvse-api** is the only domain authorization and ledger authority. Web/Mobile display and submit scoped commands; their UI is not permission proof.
- Use reusable public NativeKit and SurfaceKit patterns. Accessible tabs, forms, BottomSheets/steppers, toasts and error/retry feedback are required; visual perfection is not.
- Never move real funds, initiate production B2C, modify production DB, send member email, change roles or access secrets without explicit authorized operator approval. Production legal/provider/security signoffs must be human.
- Follow each repo's pinned Node/pnpm/uv/Expo/Gradle toolchain and AGENTS.md; compatible JavaScript repositories use Node 24.22.3 and pnpm 12.21.0. Keep repositories separate, use focused branches/PRs, and record exact SHA, test/DB environment, audit and rollback evidence.
- No personal credentials, TOTP, recovery codes, Wallet PINs, raw KYC or member financial screenshots in Git/docs/agent input.

**Current local action:** continue the workspace migration cleanup from the seven existing checkouts and record its exact results in the completion report. Preserve the mobile/API feature backlog and production **NO-GO** decision; do not repeat the completed transfer, workspace move, persistent database restore or API environment repair.
