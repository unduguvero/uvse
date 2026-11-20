# Undugu Vero multi-repository main-branch audit

> **Historical workspace inventory.** This eight-repository audit predates the user's removal of generic SurfaceKit and deprecated Django from local roots. Use the [current six-repository audit (20 November)](production-audit-2026-11-20.md). uvse-surfacekit remains active. uvse coordination repo is not yet cloned locally.

**Audit date:** 18 November 2026 (Africa/Nairobi)  
**Scope:** remote GitHub `main` trees, recent commits, package/workspace structures, current source-owned README/status/release/QA documents, and the pre-existing UVSE hub documentation.  
**Conclusion:** **production NO-GO**. This audit updates documentation only. **No implementation milestone has started and no other repository was modified.**

## Method and verification boundaries

- Confirmed all eight repositories below have `main` as their GitHub default branch, fetched exact remote head commits and recursive source trees, and examined primary release/QA/architecture documentation in the owning repos.
- Inspected UVSE API's release decision, readiness and finance records; Mobile's main-branch migration status and physical-device QA; NativeKit's release status; SurfaceKit's package verification and post-merge commits; Web's backend integration plan; Design Tokens' adoption guide; and the deprecated Django repository's ownership.
- A **GitHub `main` commit is not proof that a local checkout is on that commit**, that the working tree is clean, or that any tests ran at the newly observed head. The user reports that all local repos are on `main`; this assistant cannot inspect their Ubuntu filesystem. A reproducible local verification command is below.
- Source documents provide dated evidence with different scopes. Older snapshots may be stale; use an explicitly scoped latest run, not optimistic extrapolation. No live hosting/production access, database or provider transactions, real CI executions, device screenshots, or secret systems were accessed in this audit.

## All repositories: remote main state

| Repository | Remote `main` SHA at audit | Repo structure / established evidence | Status and next verification |
| --- | --- | --- | --- |
| [uvse](https://github.com/miannilisso/uvse) | `b2e33ef0c8246b1f328141ca42a727d35e001c5e` **before this audit's doc commits** | Root README plus `docs/` Markdown and JSON manifest; no apps/services directories | **Docs foundation only**; Control Center, Starlight host, evidence/health and MCP still planned |
| [uvse-api](https://github.com/miannilisso/uvse-api) | `01531377f6c0026e1cbd8316b28b764d859f9189` | FastAPI, Alembic, SQLAlchemy, PostgreSQL/Redis/Celery foundations; domain policy, IAM/onboarding, wallet/ledger/finance/notifications code and extensive tests | **Substantial implementation, PRODUCTION NO-GO** per [API go/no-go](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md) |
| [uvse-web](https://github.com/miannilisso/uvse-web) | `204114a6d9f9d3bedbe1578041f7ecdff419fac6` | Three Next.js apps (Admin, Client, Studio), local design tokens; server-only FastAPI liveness bridge | **Early web migration**; historical docs still call Django authoritative; no verified FastAPI-backed login/finance web journey |
| [uvse-mobile](https://github.com/miannilisso/uvse-mobile) | `f3e8829b227ddf90b589733f7d515ecfaa6788e6` | Expo Admin and Client plus shared API/auth/contracts/runtime packages; latest HTML-reference visual-parity work | **NativeKit source cutover complete; visual and full device release acceptance open**; finance/provider writes not device-verified |
| [uvse-nativekit](https://github.com/miannilisso/uvse-nativekit) | `3d180730f6fdd3c8235bb984e901206502cbb515` | React Native/Expo core and nine supporting packages, gallery/QA; Expo patch-alignment follow-up | **Pre-release**, verified packed alpha.6 consumer; CI, tablet/iOS, accessibility, signing and production acceptance pending |
| [uvse-surfacekit](https://github.com/miannilisso/uvse-surfacekit) | `f13b0243a6ded1871bb30a49f1ce987e7c0f28a6` | React 19 web library, 61 components, 12 patterns, Storybook, Next/Vite/Astro consumer tests; post-merge Astro preview test adjustment | **Library acceptance verified at earlier release candidate; host adoption and immutable publication still pending**; do not claim fresh tests on the latest head |
| [uvse-design-tokens](https://github.com/miannilisso/uvse-design-tokens) | `34bc989be190ee19b5ecb4434fa9f0d6a5c767ee` | Independent framework-neutral brand token foundation and adoption guide | **Internal foundation**; downstream ownership/versioned adoption remains to be proven |
| [undugufcms](https://github.com/miannilisso/undugufcms) | `f7a75894be4cee5af13aa905bd059ba791878ff3` | Historical Django system and its own archived code/docs | **Deprecated reference-only**, not an active UVSE API/runtime dependency |

All eight default to `main` **remotely**. This audit did **not** switch branches, run `git pull`, merge anything, or create application code in these repositories.

## API domain and production-readiness findings

**Authoritative release record:** [uvse-api production go/no-go](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md), recorded **17 November 2026**, says **NO-GO**. Major blocking gates are Kenyan legal/custody/privacy signoff; production hosting, TLS, secrets, backup/PITR and successful restore; Daraja/Resend sandbox callbacks/delivery; monitored workers/support/on-call response; independent security review; audit/notification recipient policy; role/scope route coverage and mobile acceptance.

The [finance progress record](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/finance-audit-notifications-progress.md) describes implemented audit/inbox/outbox, KES ledger, wallet/hold/reconciliation, internal transfers, approval/fee policies, STK/B2C intents, contributions and additional Grow backend portions. **Implemented API contracts and automated tests do not prove sandbox provider settlement or production enablement.** The [finance runbook](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/FINANCE_OPERATIONS_AND_RELEASE.md) is an operational **draft** and retains NO-GO.

**Test evidence is environment-specific:** the latest explicit API readiness entry reports lock/Ruff/format/mypy (209 files)/Pyright/architecture checks passed, and `env -u UVSE_TEST_DATABASE_URL uv run pytest -q` reported **212 passed, 662 skipped**. The skipped PostgreSQL tests **cannot** be counted as passed. A separate reusable E2E verifier passed eight synthetic-account login/workspace/refresh/inbox/scoped-read journeys; it is not a substitute for the guarded full Postgres persistence suite. An earlier audit cites 874 tests with no skips at an earlier checkpoint: do not combine these as the same run.

**Document conflict:** the opening API README still describes Finance/Communications as unavailable while later implementation documents and domain tests describe finance/audit/notifications code. That wording needs source-backed reconciliation in **uvse-api**, not a decision made in this hub. The audit did not change it.

## Mobile and NativeKit current-source findings

[Mobile's route-migration status](https://github.com/miannilisso/uvse-mobile/blob/main/docs/nativekit-migration/MIGRATION_STATUS.md) (18 November) states **zero legacy UI-kit/design-token imports** across **58 routes, two app modules, 16 runtime modules**. Both apps consume checksummed `@uvse/nativekit@0.2.0-alpha.6`, SHA-256 `54f6ddd718d731bbdffc83e8a36d5e3452dc14170beacc4848e03e1d463c44a2`. Source migration is **complete**, but no route is universally release-accepted.

The 18 November [mobile QA record](https://github.com/miannilisso/uvse-mobile/blob/main/docs/nativekit-migration/QA_EVIDENCE.md) reports frozen install, contract, lint, typecheck, tests and both Expo web exports passing after HTML-reference parity work. Its test breakdown includes 21 NativeKit boundary assertions, Client **114**, Admin **105**, mobile runtime **67**, API client **71**, auth **64**, contracts **4**; these are different tasks/suites, not one undifferentiated count. The reference prototype has **139 separately hashed images**, which are **not app screenshots**.

The mobile QA record also describes Samsung SM-A165F current-source screenshots from previously installed aligned development containers with **new JavaScript served by Metro**: Client Home/Finance/Grow (four tabs)/Community/Settings in light/dark, Security Center light, first-step Deposit/Send/Withdraw sheets opened and canceled; Admin Home/Finance/Community/Settings/Action menu and Foundation Grow unsupported scope in light/dark. No provider or finance mutation was submitted, and no new native APK was built after these JS changes. Screenshots were kept in ignored `_local` directories, not reviewed through this GitHub audit. Dark/Light appearance, full role scope, accessibility, dynamic type, tablets/iOS, signing and end-to-end money/consent flows remain bounded by their separate evidence.

The [NativeKit status](https://github.com/miannilisso/uvse-nativekit/blob/main/STATUS.md) reports packed alpha.6 verification and Android phone smoke, but explicitly **not production-certified**. Current main `3d180730` includes an additional Expo patch-alignment commit after the existing status document's main checkpoint. Do not assert its entire package suite passed again at that newer SHA without new results.

## SurfaceKit and Web findings

[SurfaceKit](https://github.com/miannilisso/uvse-surfacekit) **PR #1 and PR #2** were merged. The accepted dependency-refresh lineage includes commit `82f3ee2`; the **latest remote main head is now `f13b024`**, with follow-up merges and an Astro preview-runner adjustment. Earlier user-supplied local acceptance: **212/212** components, **12/12** clean Next/Vite consumers, **306/306** Storybook browser/a11y checks, **five** Astro/Starlight checks, frozen lockfile, **89** production-license records and up-to-date third-party notices. Those results were obtained before the last main-only Astro test adjustment; rerun affected tests when claiming verification of `f13b024`. The package is **not shown as immutably published or adopted by the actual uvse-web apps**.

[uvse-web's integration doc](https://github.com/miannilisso/uvse-web/blob/main/docs/architecture/backend-integration.md) remains an early transition plan: the `/api/platform-health` bridge queries FastAPI liveness without forwarding credentials; it does not implement authenticated Client/Admin domain actions. Its README and integration docs still position Django as authority pending cutover. This **contradicts the independent FastAPI-first API/mobile design** and must be resolved by an explicit web-app route/auth/data migration audit. The old Django repo is not a valid runtime fallback for new UVSE implementations.

[uvse-design-tokens adoption guide](https://github.com/miannilisso/uvse-design-tokens/blob/main/docs/ADOPTION.md) references an older `@nwl/surfacekit` migration sequence; the current web library is `@uvse/surfacekit`. Clarify canonical token ownership and publish/adoption paths before editing any consumer. Do not imply that updating the token repo automatically changes the apps.

## Updated release and milestone posture

| Workstream | Evidence-backed label | Blocker / next action |
| --- | --- | --- |
| UVSE docs hub | **implemented (Markdown)** | Starlight hosting, private access, link/build checks, status ingestion still unimplemented |
| API IAM/onboarding | **implemented, partially tested** | Role/product scope, guarded PG runs, cross-audience and release signoffs |
| API finance/audit/notifications | **implemented, not production accepted** | Sandbox Daraja/Resend, funding, settlement, recipient policies, workers, audit and reconciliation |
| Mobile NativeKit source migration | **source complete; acceptance open** | Device routes, onboarding/security mutations, full accessibility, tablet/iOS, release signing |
| Mobile visual parity | **in progress** | Quantitative layouts, current binary QA, different tenant/role cases |
| NativeKit library | **pre-release verified subset** | SDK/runtime, CI, accessibility and release approval |
| SurfaceKit library | **isolated acceptance passed at earlier main** | Fresh current-head verification, immutable artifact and host adoption |
| uvse-web | **early integration** | Django/FastAPI ownership correction, real BFF/auth and API-backed web journeys |
| Shared token adoption | **foundation only** | Canonical CSS/token integration and consumer tests |
| Control Center, Starlight site, evidence/health, MCP | **planned** | No code or deployment exists in uvse |
| **UVSE production** | **NO-GO** | API release decision and all unresolved P0 gates |

**Milestone policy:** finish this documentation-only audit first. Do not scaffold apps, wire MCP, run migrations, or change source in other repos until reviewed owner/scope/readiness decisions have been made. The next milestone remains a protected read-only hub/docs foundation, **after** reconciling API/web boundaries and access model.

## Workstation validation: local main status and divergence

The user reported every local checkout is on `main`. Run the following on the Ubuntu workstation to confirm branch, cleanliness and exact correspondence with GitHub; this step was **not run by the assistant**:

```bash
cd ~/Projects/undugu-vero
for repo in uvse uvse-api uvse-web uvse-mobile uvse-nativekit uvse-surfacekit uvse-design-tokens undugufcms; do
  printf '\n=== %s ===\n' "$repo"
  if [ ! -d "$repo/.git" ] && [ ! -f "$repo/.git" ]; then
    echo "NOT A LOCAL GIT CHECKOUT"; continue
  fi
  git -C "$repo" status -sb
  git -C "$repo" branch --show-current
  git -C "$repo" fetch --prune origin
  printf 'local: '; git -C "$repo" rev-parse --short HEAD
  printf 'origin/main: '; git -C "$repo" rev-parse --short origin/main
  git -C "$repo" rev-list --left-right --count main...origin/main
done
```

The final two counts show commits only on local main vs only on remote main. A `0 0` result plus a clean worktree confirms local/remote parity; do not automatically hard-reset or discard changes if they differ.

## Cross-repository reconciliation register

1. **P0 release decision:** keep API NO-GO until legal, provider, hosting/recovery, operations and security gates have named owners and verified evidence.
2. **API source/docs discrepancy:** audit active finance and communications endpoints, tests, contracts and migrations, then update the old README summaries.
3. **API ↔ mobile state:** run guarded PostgreSQL persistence suite and compare OpenAPI/mobile schemas; do not confuse synthetic E2E reads with settled finances.
4. **Web Django conflict:** inspect active Admin/Client BFFs, identity/session cookies, Sanity legal content and integration plan before claiming FastAPI migration.
5. **NativeKit device/release:** complete current-release APK, iOS/tablet, accessibility and optional integration acceptance; resolve Metro/LogBox warnings without suppression.
6. **Mobile visual parity:** review physical screenshots against the 139-reference-state inventory; protected workflows need real staging tests, not prototype outputs.
7. **SurfaceKit provenance:** verify post-merge current head, publish immutable artifact with digest; downstream web/hub consumers must pin it.
8. **Token convergence:** choose canonical role tokens and package transport without copying native components into browser app.
9. **Hub security:** define platform-only entry, private docs delivery, audit, data plane and operator approval boundaries before implementation.

**Source-of-truth hierarchy:** repo Git HEAD and current inspected source for implementation; owners' release/QA records for test evidence; actual measured deployment/provider evidence for operational acceptance. The root hub document aggregates but does not supersede a repo's restrictive go/no-go.
