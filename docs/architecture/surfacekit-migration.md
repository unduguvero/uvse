---
title: UVSE SurfaceKit Adoption and Migration
description: Completed web library import and test evidence; remaining downstream integration and release work.
---

> **Launch scope updated on 20 November:** [mobile-only first release](../readiness/mobile-only-launch-scope-2026-11-20.md). UVSE SurfaceKit remains an active maintained repo, but packaging and integrating the browser UI is **not required for the first Expo Client/Admin launch**. Existing earlier acceptance results are unchanged.

> **Current 20 November note:** uvse-surfacekit remains one of the six **active** repositories; only the old generic SurfaceKit was removed. See [latest audit](../status/production-audit-2026-11-20.md). The prior 212 unit / 12 consumer / 306 Storybook / five Astro passes belong to a reported local acceptance lineage, not a deployed or immutable published web-app consumer. Functional web adoption is the next in-scope task; do not rebuild the library.

# UVSE SurfaceKit adoption and migration

## Current status — foundation complete, downstream migration not complete

The original pack described uvse-surfacekit as an empty destination and advised importing from the legacy source. **That work is now complete**: the standalone @uvse/surfacekit library was imported and verified, then [PR #1](https://github.com/miannilisso/uvse-surfacekit/pull/1) and [PR #2](https://github.com/miannilisso/uvse-surfacekit/pull/2) were merged. Accepted local-test lineage: **82f3ee2e75019e0969ac6ffa92da9cca422dc51e**; **current GitHub main at the 18 November workspace audit: f13b0243a6ded1871bb30a49f1ce987e7c0f28a6** after follow-up merges and an Astro-runner test change. Earlier results are not automatic proof of tests rerun on this newer head.

Keep legal attribution intact (LICENSE, NOTICE, THIRD_PARTY_NOTICES.md). Do **not** rerun the old source-import instructions; they are migration history only. Preserve independent repository ownership and avoid copying old .git history or secrets.

## Verified package surface

| Evidence | Confirmed outcome |
| --- | --- |
| Component and pattern contract | 61 components, 12 enterprise patterns |
| Gallery | 73 Storybook stories |
| Unit tests | 212/212 passed |
| Clean Next.js and Vite consumers | 12/12 passed |
| Storybook browser/a11y | 306/306 passed |
| Astro 7.4.12 + Starlight 0.43.1 | Five isolated checks passed: static/SSR, layout hit-test, React hydration, dark/light tokens, dialog portal/Escape |
| Dependency graph | frozen lockfile installation passed |
| Production licenses and attributions | 89 packages passed; notices checked |
| GitHub Actions | not used as gate due account-level failures |

Local test evidence is not a released package, current-head suite run, web host integration or production acceptance. See the [full cross-repo audit](../status/workspace-main-audit-2026-11-18.md) and [status snapshot](../status/current-state-2026-11-18.md).

## Component and host boundaries

**SurfaceKit** owns presentational components, controls, tabs, cards, dialogs, forms, table visuals, charts, icons, status and enterprise patterns.  
**Host web apps** own authenticated routing, CSRF, API fetching, state, tenant selection, permission enforcement, finance and notifications.  
**NativeKit** remains the independent React Native UI system.

The verified public import contract uses:

    import { Button } from "@uvse/surfacekit/components/button"
    import "@uvse/surfacekit/globals.css"

Import compiled package paths only. A packaged React library supports multiple hosts, but only tested combinations should be listed as verified.

## Astro and Starlight specifics

The isolated fixture proved a tarball-installed React island using **client:load** in Starlight. Coexistence requires Starlight's Tailwind v4 compatibility layer, the React integration, CSS import, and an actual docs collection; its test explicitly checks sidebar hit-testing rather than using forced Playwright clicks. SSR/hydration, theme toggling and portaled dialogs worked in the fixture. This does **not** automatically cover every component or future Starlight version.

## Remaining adoption gates

- [x] Source import and package rename completed.
- [x] Legal files preserved, policy/attribution checks passed.
- [x] Component contracts, lint, typecheck, build and unit checks passed locally.
- [x] Next/Vite packed consumers and Storybook browser tests passed locally.
- [x] Isolated Astro/Starlight packed consumer passed.
- [ ] Publish/approve an immutable versioned artifact with digest and provenance.
- [ ] Pin the artifact in uvse-web and verify role-specific end-to-end user journeys.
- [ ] Scaffold and integrate uvse/apps/control-center with tested server-side security.
- [ ] Test full screen-level visual parity, responsive behavior and host routing.
- [ ] Restore/replace reliable remote CI gating and define release ownership.
- [ ] Record rollback and upgrade plan for each consuming application.

## Safe change discipline

Future work belongs in the appropriate independent repository and reviewed PR; no new monorepo or automatic replacement of working host UI. Preserve contrast, keyboard focus and popup/portal behavior after each dependency refresh. Monitor nonfatal React act()/key warnings without hiding genuine failures.

## Explicit non-goals

No Django runtime restoration; no domain authorization or wallet logic in SurfaceKit; no implicit modification of NativeKit; no assertion that passing tarball tests equals deployed release.

