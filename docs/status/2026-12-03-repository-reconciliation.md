# Undugu Vero repository reconciliation — 3 December 2026

**Observation record generated:** 2026-12-02T22:42:20.489041+00:00 UTC / 2026-12-03T01:42:20.489041+03:00 Africa/Nairobi.

## Decision and scope

Production remains **NO-GO**. This review records source reconciliation, automated checks for the recorded commits, current provider metadata and independently inspected supplied artifacts. It does not approve customer-fund custody, real-money service, live settlement, a production deployment or a release signature.

The first launch remains Client/Admin mobile with FastAPI, PostgreSQL and necessary provider, worker, security and operational dependencies. General Web Admin/Client parity, Control Center/Starlight/MCP and web-only library adoption remain deferred. The [97 approved finance decisions](../finance/UVSE_FINANCE_DECISION_REGISTER.md), [approved policy](../finance/UVSE_FINANCE_POLICY_REGISTER.md) and all **16 launch-gate states** are preserved. Zero gates are production-released, and no owner approval has been added. See the [structured readiness ledger](readiness-evidence-2026-11-25.json), [mobile-only scope](../readiness/mobile-only-launch-scope-2026-11-20.md) and [production gates](../finance/implementation/PRODUCTION_READINESS_GATES.md).

## Repository evidence

Each source row below is tied to immutable commits and actual workflow runs. Equal Git trees establish file equality; lifecycle merge commits may retain different SHAs. The UVSE hub row is deliberately its **pre-addendum verified baseline**. Later source publication and CI for this report are recorded in the final publication inventory, avoiding a claim that this report has already verified its own future commit.

| Repository | Develop | Staging | Main | Evidence state |
| --- | --- | --- | --- | --- |
| `unduguvero-workspace` | [7e79327f01c2](https://github.com/unduguvero/unduguvero-workspace/commit/7e79327f01c2e5e7a3f1293768552703b32aeb66) | [3b6d5bc57f48](https://github.com/unduguvero/unduguvero-workspace/commit/3b6d5bc57f487175a73a084a178e90e5bc8ac871) | [6d34a307897a](https://github.com/unduguvero/unduguvero-workspace/commit/6d34a307897ab1c3e8f71564df733778cf347e0d) | verified |
| `uvse` | [8f2b04717e60](https://github.com/unduguvero/uvse/commit/8f2b04717e60346d225306282885ca17d3e363d2) | [299b2397860d](https://github.com/unduguvero/uvse/commit/299b2397860d3e20ee8b367c94b0175335bf8dcf) | [fa1270f9e8d5](https://github.com/unduguvero/uvse/commit/fa1270f9e8d5424c549f3f1b6f1c59f44a2a22a0) | pre addendum baseline |
| `uvse-api` | [f0fe537cc2da](https://github.com/unduguvero/uvse-api/commit/f0fe537cc2dac8f2d7e7001834952b25c0aa1c66) | [b579011be713](https://github.com/unduguvero/uvse-api/commit/b579011be713b37e18d156152fc12e9df9aa66ba) | [2ba0f0ee1a22](https://github.com/unduguvero/uvse-api/commit/2ba0f0ee1a22c5f523b86912a385f94b7e5030f3) | verified |
| `uvse-design-tokens` | [d217aeab7270](https://github.com/unduguvero/uvse-design-tokens/commit/d217aeab7270273b12cfe32361bacc694b2d36c2) | [3364907dc1a1](https://github.com/unduguvero/uvse-design-tokens/commit/3364907dc1a1821aa57fe64288dc3986b1dad258) | [35c3321486ec](https://github.com/unduguvero/uvse-design-tokens/commit/35c3321486ec8b7eb543fc4f9449a30a5e0bd124) | verified |
| `uvse-mobile` | [264a4cca4992](https://github.com/unduguvero/uvse-mobile/commit/264a4cca49920caa74db3ff76a21b51b141c356d) | [c0d580ba62c2](https://github.com/unduguvero/uvse-mobile/commit/c0d580ba62c23b6a9d76ffcbe10ffcca959e1a20) | [e7ccc786bc19](https://github.com/unduguvero/uvse-mobile/commit/e7ccc786bc19b90f2df83544156bde6df78547cc) | blocked |
| `uvse-nativekit` | [5fd6356c56df](https://github.com/unduguvero/uvse-nativekit/commit/5fd6356c56df3f9268dc4a736fbcba57dcddabe7) | [1955950c8ea8](https://github.com/unduguvero/uvse-nativekit/commit/1955950c8ea863e40bd78defd26f749f75807dab) | [af026aa8aedf](https://github.com/unduguvero/uvse-nativekit/commit/af026aa8aedf9605f1df32846c8d929f89efde4f) | blocked |
| `uvse-surfacekit` | [ba73c96fb721](https://github.com/unduguvero/uvse-surfacekit/commit/ba73c96fb72186fd773d84c06fede4cce11d78b7) | [3d1ec205a415](https://github.com/unduguvero/uvse-surfacekit/commit/3d1ec205a41512ece2eb7e3cecc92f47d9ca84ae) | [791ce3847373](https://github.com/unduguvero/uvse-surfacekit/commit/791ce3847373a180c4be602f6b5bd8afe67651b6) | verified |
| `uvse-web` | [2f9ec439f985](https://github.com/unduguvero/uvse-web/commit/2f9ec439f985c82daca5c859a48ef1cba4007356) | [c4f4c18364c5](https://github.com/unduguvero/uvse-web/commit/c4f4c18364c52f4d58e0148581c56cc05a22ed68) | [eb70f8cfd425](https://github.com/unduguvero/uvse-web/commit/eb70f8cfd42534724c741de6f7bd2b986222a0d0) | verified |

### Checks for the recorded commits and source resolutions

**unduguvero-workspace.** All three lifecycle branches share the reviewed 50-file develop tree and retain their histories. Required candidate and actual staging/main push checks passed. The success on the recorded develop commit is historical from November 29. Local validation passed 48 Python tests plus root-configuration restoration, shell syntax and compilation checks. This coordination repository does not confer product acceptance.

- develop: `7e79327f01c2e5e7a3f1293768552703b32aeb66`, tree `4bc7c56162520b02213b2af8881af77332f5a1e3`; [46209090883](https://github.com/unduguvero/unduguvero-workspace/actions/runs/46209090883) — success; historical push evidence for this commit; run last updated 2026-11-29T01:00:26Z.
- staging: `3b6d5bc57f487175a73a084a178e90e5bc8ac871`, tree `4bc7c56162520b02213b2af8881af77332f5a1e3`; [46978694324](https://github.com/unduguvero/unduguvero-workspace/actions/runs/46978694324) — success; fresh push evidence for this commit; run last updated 2026-12-02T21:50:50Z.
- main: `6d34a307897ab1c3e8f71564df733778cf347e0d`, tree `4bc7c56162520b02213b2af8881af77332f5a1e3`; [46979025891](https://github.com/unduguvero/unduguvero-workspace/actions/runs/46979025891) — success; fresh push evidence for this commit; run last updated 2026-12-02T21:52:42Z.

Promotion PR [#10](https://github.com/unduguvero/unduguvero-workspace/pull/10): merged; reviewed source promotion.
Candidate CI [46978375119](https://github.com/unduguvero/unduguvero-workspace/actions/runs/46978375119): success; source head `c2fd68f66935e5c0da82240fa9020478626cd92b`. Resulting merge commit `3b6d5bc57f487175a73a084a178e90e5bc8ac871` preserves tree `4bc7c56162520b02213b2af8881af77332f5a1e3`.

Promotion PR [#11](https://github.com/unduguvero/unduguvero-workspace/pull/11): merged; reviewed source promotion.
Candidate CI [46978761701](https://github.com/unduguvero/unduguvero-workspace/actions/runs/46978761701): success; source head `3b6d5bc57f487175a73a084a178e90e5bc8ac871`. Resulting merge commit `6d34a307897ab1c3e8f71564df733778cf347e0d` preserves tree `4bc7c56162520b02213b2af8881af77332f5a1e3`.

**uvse.** This row records the immutable pre-addendum develop baseline, preserving the December 1 presentation checkpoint and prior readiness evidence. Its historical documentation CI for that commit passed 43 contract tests, local links in 93 Markdown files, JSON validation, compilation, the secret scan and NO-GO rendering. Main/staging were older at that baseline. Publication of this nine-file addendum and subsequent lifecycle checks are recorded separately to avoid claiming its own future verification.

- develop: `8f2b04717e60346d225306282885ca17d3e363d2`, tree `303edd4a8e269fa8ca85475f36ad0deb9fb9d759`; [46755795769](https://github.com/unduguvero/uvse/actions/runs/46755795769) — success; historical push evidence for this commit; run last updated 2026-12-01T22:04:33Z.
- staging: `299b2397860d3e20ee8b367c94b0175335bf8dcf`, tree `77da0343f2cd8095d6215ee1c7d1e181f6155dd3`; no push evidence for this commit at this recorded baseline.
- main: `fa1270f9e8d5424c549f3f1b6f1c59f44a2a22a0`, tree `77da0343f2cd8095d6215ee1c7d1e181f6155dd3`; no push evidence for this commit at this recorded baseline.

**uvse-api.** All three lifecycle branches share the reviewed 572-blob develop tree and retain all histories. Fresh staging-candidate, actual staging, main-promotion and actual main checks passed. The actual main release matrix ran the full 1,271-test suite separately on PostgreSQL 16 and PostgreSQL 17; both passed, followed by the required verify gate. The actual main fast checks passed 365 unit/policy tests, strict typing across 283 files and Pyright with no errors or warnings. The success on the recorded develop commit is historical from December 2. All runs use guarded disposable CI databases; no hosted production database or financial acceptance was exercised.

- develop: `f0fe537cc2dac8f2d7e7001834952b25c0aa1c66`, tree `7dfe2dc6036f86b64decfadabd20c1e05f0a8f25`; [46808079539](https://github.com/unduguvero/uvse-api/actions/runs/46808079539) — success; historical push evidence for this commit; run last updated 2026-12-02T04:30:56Z.
- staging: `b579011be713b37e18d156152fc12e9df9aa66ba`, tree `7dfe2dc6036f86b64decfadabd20c1e05f0a8f25`; [46981016324](https://github.com/unduguvero/uvse-api/actions/runs/46981016324) — success; fresh check for this commit; run last updated 2026-12-02T22:22:05Z.
- main: `2ba0f0ee1a22c5f523b86912a385f94b7e5030f3`, tree `7dfe2dc6036f86b64decfadabd20c1e05f0a8f25`; [46984423084](https://github.com/unduguvero/uvse-api/actions/runs/46984423084) — success; fresh check for this commit; run last updated 2026-12-02T22:39:17Z.

Promotion PR [#17](https://github.com/unduguvero/uvse-api/pull/17): merged; History reconciliation into staging with the exact develop tree.
Candidate CI [46977512155](https://github.com/unduguvero/uvse-api/actions/runs/46977512155): success; source head `f3506d31aa57502695bbfd1935834b798c0d4028`. Resulting merge commit `b579011be713b37e18d156152fc12e9df9aa66ba` preserves tree `7dfe2dc6036f86b64decfadabd20c1e05f0a8f25`.

Promotion PR [#18](https://github.com/unduguvero/uvse-api/pull/18): merged; Staging promotion into main with the same reviewed tree.
Candidate CI [46981126713](https://github.com/unduguvero/uvse-api/actions/runs/46981126713): success; source head `b579011be713b37e18d156152fc12e9df9aa66ba`. Resulting merge commit `2ba0f0ee1a22c5f523b86912a385f94b7e5030f3` preserves tree `7dfe2dc6036f86b64decfadabd20c1e05f0a8f25`.

**uvse-design-tokens.** All three lifecycle branches share the reviewed 20-blob develop tree and preserve their histories. Both promotion candidates and actual staging/main pushes passed the frozen dependency installation and repository pnpm check. The success on the recorded develop commit is historical from November 27. No product behavior, dependency or release-policy changes were introduced by the history reconciliation.

- develop: `d217aeab7270273b12cfe32361bacc694b2d36c2`, tree `ef447c3c3d434c321bad460abadcdbeb5ec3796d`; [45928881722](https://github.com/unduguvero/uvse-design-tokens/actions/runs/45928881722) — success; historical push evidence for this commit; run last updated 2026-11-27T02:32:09Z.
- staging: `3364907dc1a1821aa57fe64288dc3986b1dad258`, tree `ef447c3c3d434c321bad460abadcdbeb5ec3796d`; [46978520693](https://github.com/unduguvero/uvse-design-tokens/actions/runs/46978520693) — success; fresh check for this commit; run last updated 2026-12-02T21:49:52Z.
- main: `35c3321486ec8b7eb543fc4f9449a30a5e0bd124`, tree `ef447c3c3d434c321bad460abadcdbeb5ec3796d`; [46979093732](https://github.com/unduguvero/uvse-design-tokens/actions/runs/46979093732) — success; fresh check for this commit; run last updated 2026-12-02T21:53:08Z.

Promotion PR [#7](https://github.com/unduguvero/uvse-design-tokens/pull/7): merged; reviewed source promotion.
Candidate CI [46978060012](https://github.com/unduguvero/uvse-design-tokens/actions/runs/46978060012): success; source head `7c017880e9a31ad7d3c444e96610d1a5cf1a1554`. Resulting merge commit `3364907dc1a1821aa57fe64288dc3986b1dad258` preserves tree `ef447c3c3d434c321bad460abadcdbeb5ec3796d`.

Promotion PR [#8](https://github.com/unduguvero/uvse-design-tokens/pull/8): merged; reviewed source promotion.
Candidate CI [46978670715](https://github.com/unduguvero/uvse-design-tokens/actions/runs/46978670715): success; source head `3364907dc1a1821aa57fe64288dc3986b1dad258`. Resulting merge commit `35c3321486ec8b7eb543fc4f9449a30a5e0bd124` preserves tree `ef447c3c3d434c321bad460abadcdbeb5ec3796d`.

**uvse-mobile.** The reviewed two-file candidate updates four Expo catalogue patch versions and the lockfile, then corrects dependency leaves affected by the [cross-spawn](https://github.com/advisories/GHSA-ghv9-86vm-4v8m) and [ws](https://github.com/advisories/GHSA-37g9-w4hg-h9qr) advisories; 335 other blobs, all 14 immutable vendor archives, app version fields and release-age policy remain unchanged. All lifecycle refs remain unchanged. After explicit user authorization, the exact candidate production audit command pnpm audit --prod --json reported 0 critical, 0 high, 8 moderate and 2 low findings and exited 1 because lower-severity findings remain. Satisfying a high-severity threshold is an interpretation of those counts, not a separately executed final high-threshold command or an all-clean audit. Final hosted CI failed at frozen installation on 12 young Expo entries; application checks were not reached and Android was skipped. Historical develop/main successes do not validate this new candidate or establish fresh device acceptance. These dependency findings do not establish exploitability of the supplied APKs.

- develop: `264a4cca49920caa74db3ff76a21b51b141c356d`, tree `72db24b0b636e5ab9140c9771570f58b57d0aaab`; [46708299135](https://github.com/unduguvero/uvse-mobile/actions/runs/46708299135) — success; historical push evidence for this commit; run last updated 2026-12-01T17:57:34Z.
- staging: `c0d580ba62c23b6a9d76ffcbe10ffcca959e1a20`, tree `14df9b2f928b486e70966b2ca16b37643b92ca2d`; no push evidence for this commit at this recorded baseline.
- main: `e7ccc786bc19b90f2df83544156bde6df78547cc`, tree `14df9b2f928b486e70966b2ca16b37643b92ca2d`; [45934213217](https://github.com/unduguvero/uvse-mobile/actions/runs/45934213217) — success; historical push evidence for this commit; run last updated 2026-11-27T04:12:59Z.

Unmerged candidate [5b9731df02c7](https://github.com/unduguvero/uvse-mobile/commit/5b9731df02c7e456430a1c39d2cbeae0143a8e8a), tree `7a3a619d6a6723c584ecd90325fe22f289322e78`, [PR #11](https://github.com/unduguvero/uvse-mobile/pull/11).
Candidate check [46984690047](https://github.com/unduguvero/uvse-mobile/actions/runs/46984690047): failure at `2026-12-02T22:25:18Z`; head `5b9731df02c7e456430a1c39d2cbeae0143a8e8a`.

Current source blocker: ERR_PNPM_MINIMUM_RELEASE_AGE_VIOLATION rejected 12 of 1,149 checked records under the unchanged policy. Conservative retry is after December 3 at 18:48:38 EAT (15:48:38 UTC); full fresh hosted CI must then pass before review for merging. Neither age-policy exclusions nor a forced promotion were used.

**uvse-nativekit.** The reviewed three-file candidate updates the two Expo example manifests and the lockfile, including fixes for [cross-spawn](https://github.com/advisories/GHSA-ghv9-86vm-4v8m) and [ws](https://github.com/advisories/GHSA-37g9-w4hg-h9qr) dependency advisories; 348 other blobs and canonical archives remain unchanged. All lifecycle branches remain at their previous heads. After the user explicitly authorized dependency metadata disclosure, the exact candidate's local production audit at the configured high threshold exited 0 with 0 critical, 0 high, 3 moderate and 1 low finding. Its hosted frozen install actually failed on nine young Expo entries; downstream hosted audit, source validation and bundle checks did not run. The local audit result applies to the unmerged candidate, while historical lifecycle successes predate the current findings. Exploitability of the supplied APKs remains unassessed.

- develop: `5fd6356c56df3f9268dc4a736fbcba57dcddabe7`, tree `1ed4534faf5c04cb2c294208479485a41634b46e`; [45929658804](https://github.com/unduguvero/uvse-nativekit/actions/runs/45929658804) — success; historical push evidence for this commit; run last updated 2026-11-27T02:47:44Z.
- staging: `1955950c8ea863e40bd78defd26f749f75807dab`, tree `ee762c9d2c9c867094a967685cbad1c07264848e`; no push evidence for this commit at this recorded baseline.
- main: `af026aa8aedf9605f1df32846c8d929f89efde4f`, tree `ee762c9d2c9c867094a967685cbad1c07264848e`; [45929658178](https://github.com/unduguvero/uvse-nativekit/actions/runs/45929658178) — success; historical push evidence for this commit; run last updated 2026-11-27T02:48:21Z.

Unmerged candidate [21c22b5020df](https://github.com/unduguvero/uvse-nativekit/commit/21c22b5020df102b6f0acfb978607db341aa4c6b), tree `8f7b95a3ccee1325e9dda5d2695e6f9bd96fde09`, [PR #13](https://github.com/unduguvero/uvse-nativekit/pull/13).
Candidate check [46983641613](https://github.com/unduguvero/uvse-nativekit/actions/runs/46983641613): failure at `2026-12-02T22:18:58Z`; head `21c22b5020df102b6f0acfb978607db341aa4c6b`.

Current source blocker: ERR_PNPM_MINIMUM_RELEASE_AGE_VIOLATION rejected 9 entries under the unchanged 1,440-minute policy. Conservative NativeKit retry is December 3 at 18:48 EAT; a common retry after both NativeKit and Mobile become eligible is after 18:48:38 EAT (15:48:38 UTC). Eligibility alone is not a pass: fresh frozen install and all required hosted source, audit, packed-consumer and bundle checks remain mandatory before review and lifecycle merges.

**uvse-surfacekit.** All three lifecycle branches share the reviewed 398-blob develop tree and preserve their histories. Both promotion candidates and actual staging/main pushes passed. Actual main logs report 212 component tests in 73 files, 12 clean Next.js/Vite acceptance tests in 3 files, and 306 Storybook browser interactions in 74 files; package build and distributable-tarball validation also passed. The success on the recorded develop commit is historical from November 27. These are package/consumer checks, not general Web business-parity or production acceptance.

- develop: `ba73c96fb72186fd773d84c06fede4cce11d78b7`, tree `daa26bcc1e5add9268886323ef0847e3d53467c8`; [45928883383](https://github.com/unduguvero/uvse-surfacekit/actions/runs/45928883383) — success; historical push evidence for this commit; run last updated 2026-11-27T02:41:54Z.
- staging: `3d1ec205a41512ece2eb7e3cecc92f47d9ca84ae`, tree `daa26bcc1e5add9268886323ef0847e3d53467c8`; [46980569060](https://github.com/unduguvero/uvse-surfacekit/actions/runs/46980569060) — success; fresh check for this commit; run last updated 2026-12-02T22:09:44Z.
- main: `791ce3847373a180c4be602f6b5bd8afe67651b6`, tree `daa26bcc1e5add9268886323ef0847e3d53467c8`; [46982602870](https://github.com/unduguvero/uvse-surfacekit/actions/runs/46982602870) — success; fresh check for this commit; run last updated 2026-12-02T22:20:15Z.

Promotion PR [#9](https://github.com/unduguvero/uvse-surfacekit/pull/9): merged; reviewed source promotion.
Candidate CI [46978002564](https://github.com/unduguvero/uvse-surfacekit/actions/runs/46978002564): success; source head `6355fee253357687dc290d75365eb61c280020e2`. Resulting merge commit `3d1ec205a41512ece2eb7e3cecc92f47d9ca84ae` preserves tree `daa26bcc1e5add9268886323ef0847e3d53467c8`.

Promotion PR [#10](https://github.com/unduguvero/uvse-surfacekit/pull/10): merged; reviewed source promotion.
Candidate CI [46980727716](https://github.com/unduguvero/uvse-surfacekit/actions/runs/46980727716): success; source head `3d1ec205a41512ece2eb7e3cecc92f47d9ca84ae`. Resulting merge commit `791ce3847373a180c4be602f6b5bd8afe67651b6` preserves tree `daa26bcc1e5add9268886323ef0847e3d53467c8`.

**uvse-web.** All three lifecycle trees match. Fresh promotion and actual staging/main push checks passed, including 18 scoped PWA/legal/KYC tests, lint/types, the secret scan and frozen-lockfile checks. The success on the recorded develop commit is historical from December 1. Full application build remains dispatch-only and was skipped in these ordinary workflows; general Web parity and hosting acceptance remain outside this mobile launch review.

- develop: `2f9ec439f985c82daca5c859a48ef1cba4007356`, tree `ab4566efcb5d2123bf49d3ee35cf30c9ab7471c6`; [46708933474](https://github.com/unduguvero/uvse-web/actions/runs/46708933474) — success; historical push evidence for this commit; run last updated 2026-12-01T17:57:04Z.
- staging: `c4f4c18364c52f4d58e0148581c56cc05a22ed68`, tree `ab4566efcb5d2123bf49d3ee35cf30c9ab7471c6`; [46978486748](https://github.com/unduguvero/uvse-web/actions/runs/46978486748) — success; fresh push evidence for this commit; run last updated 2026-12-02T21:50:15Z.
- main: `eb70f8cfd42534724c741de6f7bd2b986222a0d0`, tree `ab4566efcb5d2123bf49d3ee35cf30c9ab7471c6`; [46979055328](https://github.com/unduguvero/uvse-web/actions/runs/46979055328) — success; fresh push evidence for this commit; run last updated 2026-12-02T21:53:24Z.

Promotion PR [#12](https://github.com/unduguvero/uvse-web/pull/12): merged; reviewed source promotion.
Candidate CI [46977648662](https://github.com/unduguvero/uvse-web/actions/runs/46977648662): success; source head `a7e0b462cd9b3f7f3fed1531d7752a9c45124744`. Resulting merge commit `c4f4c18364c52f4d58e0148581c56cc05a22ed68` preserves tree `ab4566efcb5d2123bf49d3ee35cf30c9ab7471c6`.

Promotion PR [#13](https://github.com/unduguvero/uvse-web/pull/13): merged; reviewed source promotion.
Candidate CI [46978652443](https://github.com/unduguvero/uvse-web/actions/runs/46978652443): success; source head `c4f4c18364c52f4d58e0148581c56cc05a22ed68`. Resulting merge commit `eb70f8cfd42534724c741de6f7bd2b986222a0d0` preserves tree `ab4566efcb5d2123bf49d3ee35cf30c9ab7471c6`.

The API reconciliation preserves its verified develop tree, including all 572 blobs, migrations, approved finance behavior, immutable action pins and conservative test selection. The branch-unique main/staging changes were equivalent ignore-rule edits; all 16 effective patterns matched. Develop separately contained 65 newer commits and 203 changed files compared with main at the initial audit. Develop's current formatting was adopted explicitly while preserving all histories. No duplicate ignore rule or cosmetic regression cycle was introduced. The unchanged workflow requires full PostgreSQL 16/17 release regression on main; the record above distinguishes baseline checks from later checks for the recorded commits.

The hub retains its 112-file develop baseline, the December 1 presentation checkpoint and historical finance reports. The integration adds this Markdown/JSON record, dated navigation, current source references and one evidence record; all gate states, owner assignments, remaining-proof lists, approval absence and readiness validation rules are unchanged. No raw uploaded report is imported into Git.

## Hosted API, databases and recovery

The public readiness endpoint [GET /health/ready](https://uvse-production-api.hcode.site/health/ready) returned **HTTP 200** with `{"status":"ready"}` at **2026-12-02T22:33:10.079598+00:00** using the descriptive application User-Agent `UnduguVero-Repository-Status-Review/1.0`. This was a TLS-verified, unauthenticated read. It does not demonstrate a business transaction, authentication or provider settlement. The earlier HTTP observation at `2026-12-02T21:40:30.359696+00:00` remains in the companion JSON as history.

The latest provider runtime/deployment reads, compiled at **2026-12-02T22:33:10Z**, report the API running/awake with `cached=false`, no crash loop, active deployment, pending action or suspension. Individual provider GET timestamps were not retained. The earlier database and backup record, compiled at **2026-12-02 21:42:44 UTC**, records PostgreSQL 512 MB and Redis 256 MB running with external access disabled. Those database/backup reads were not repeated in the latest refresh. The reviewed environment-variable listing returned an internal error; this review makes no fresh claims about individual runtime feature flags.

The current successful manual deployment is `d70b0887-cbbe-4990-b843-163e70f7adc4`, finished at `2026-12-02T04:18:17.119Z`. Provider `commitSha` and `branch` are null. Its build log identifies image manifest-list digest `sha256:7ded4d221e5ff8af3fb2e93e09e35fcd245d03b0bd437fc91862d667dd3bb605`. This image digest is distinct from a source-archive SHA-256.

Backup policy `17a793da-8d9b-432b-a1c1-fe0c69f98c76` is enabled with cron `55 2 * * *`, seven-day retention and `lastFailureAt=null`. The cron timezone was not verified. The explicit latest success is **2026-12-02T00:55:52.616939Z**; the separate `lastBackupAt` field is older and is not substituted for it. Four backup artifacts are reported ready:

| Backup artifact | Created UTC | Bytes | State |
| --- | --- | ---: | --- |
| `564a627f-206c-47c4-8f04-080d75502506` | 2026-12-02T00:55:52.557031Z | 685,951 | ready |
| `44f79e1b-8c0a-4a56-bb76-ec776583ab4d` | 2026-12-01T15:50:18.553018Z | 681,955 | ready |
| `aede9239-0214-4dcc-9495-bb0d626982b9` | 2026-12-01T02:33:21.744018Z | 681,137 | ready |
| `28556659-fc03-4c0d-9ed2-73e8ad6be9f9` | 2026-11-30T19:31:59.149962Z | 96,703 | ready |

No backup contents were retrieved and no provider restore was performed. The observed credential does not expose `backups:restore`; an authorized isolated restore, resulting database/application checks and attributable operational review remain required. Supplied disposable-database rehearsals and available backup metadata do not prove recovery of the hosted backup.

### Corroborated source mapping and remaining attestation

The provider deployment ID matches `backend_deployments.uvse.serving_deployment` in the supplied release manifest. Its declared archive SHA-256 is `21bdd115149de651fd18da276b2803d5c2c3834a21504ae5b267014e3ea08acf` (883,049 bytes), with **base-only** commit `b5769c1484447dbfa34a8471aef168282b18c8ef` and source patch SHA-256 `44ddc830cfd09736d5fa52f125fa90a69595d059c09bd14413b99b6db94d70e2`. The manifest explicitly records `commit_is_base_only=true`; the base alone is not exact deployed source.

Later declared source commits are supervisor `22e1bd37ce77a2ac15c4ba4c3d18c5520a916fa0`, recurring queue `08830f8ea349c6452dd23ec69bf43ab7bf796b34` and goal closeout `f0fe537cc2dac8f2d7e7001834952b25c0aa1c66`. All resolve in current API develop ancestry. Independently hashed current-source contents match all five declared runtime module values:

| Current API path | SHA-256 matching supplied runtime declaration |
| --- | --- |
| `src/uvse_api/api/journeys/finance_contribution_programs.py` | `5b2997c5cadc53069d76fad32b2a9d30f4faa7ddc3331cd8381796fbf8e4fd43` |
| `src/uvse_api/api/journeys/transport.py` | `2746005605de669d4d86271522be5d6c8a9fb27653971ed7d0e65388e7779526` |
| `src/uvse_api/domains/finance/contribution_programs/service.py` | `d37de8d6cbb78f65706b82705eac670b0d8506d2e10a445102e19d3fc0abd590` |
| `uvse-hcode-service.py` | `e489739f4e078189d5b05db03cae946110d1d69cf95b6d7554a1063ee514abee` |
| `src/uvse_api/api/journeys/finance_contribution_recurrence.py` | `47bf8574db12bc47c2e8fdc2efe57a6ff56995a376381b3a9469c4756a9cf944` |

These matches corroborate the supplied lineage and selected file bytes. The source archive and patch bytes were not supplied for independent reconstruction, and no independent image-to-source attestation has been established. No source-archive hash is presented as an image digest.

## Android artifacts and reported physical evidence

Independent read-only inspection recomputed the supplied UVSE APK hashes and checked official Android SDK Build Tools 36.0.0 `apksigner`/`aapt2` results. Both artifacts match the archive's SHA256SUMS **and the current supplied release manifest**.

| Artifact | Package / versionCode | SHA-256 |
| --- | --- | --- |
| `uvse-admin-production-v11.apk` | `com.nanelabs.undugu.admin` / 11 | `1ad56e7d1c77579954d01aa80b5dd468d3d88ebdffd9370bf7d62d4ca9a42b16` |
| `uvse-client-v8-production-v10.apk` | `com.nanelabs.undugu.member` / 10 | `f648ea36c91c07d67f30fa7b416cca780e4257c580c2e65184e7988687257dd5` |

Both APKs report versionName 0.1.0, minSDK 24, targetSDK 36, compileSDK 37, arm64-v8a and `debuggable=false`. APK Signature Scheme v2 verifies with exactly one signer. The common certificate SHA-256 is `fac61745dc0903786fb9ede62a962b399f7348f0bb6f899b8332667591033b9c`; its DN identifies it as `CN=Android Debug`. Successful verification establishes signature integrity under that certificate; production release-signing provenance remains unestablished.

The user-supplied readiness record updated at **2026-12-02T07:20:52+03:00** reports current Admin 11/Client 10 installation, coexistence and cold starts as PASS. It still marks **both business/device-journey rows BLOCKED**. Reported partial scope includes an authorized Admin branch-review queue, Client member/V8 navigation and profile/status readback, plus cold relaunch. Isolated finance rehearsals are reported separately from live acceptance. Remaining CBO/branch roles, office workflows, independent live financial approval/settlement and remaining wallet journeys are open. These are dated supplied observations, not physical tests replayed by this review.

Current Mobile package IDs agree, but committed `apps/admin/app.json`/`apps/client/app.json` at the inspected source record Admin 7/Client 4, whereas these APKs are Admin 11/Client 10. No committed override or generated native project binds those higher versions; APK inspection identifies no source Git SHA. The manifest references `admin-v11-source-inputs.sha256`, `client-v10-source-inputs.sha256` and a current redacted device receipt; those raw receipts were not supplied. Exact APK-to-source/build-input provenance and independently verified current installed-byte binding remain open. Earlier Admin 9/Client 4 physical digest rows are dated history and are not confused with the current matching UVSE artifact hashes.

No APK was modified, rebuilt, installed or executed during this review. Credentials, member/KYC records, personal account identifiers and device serials are excluded from the published report and Git. The companion JSON records only necessary sanitized evidence and input file identities.

## Governance, verification and next acceptance

GitHub branch metadata reported `protected=false` for the inspected API/hub lifecycle branches. Their ruleset GETs returned 403 with a plan-availability message. This is a current server-side enforcement/access limitation, not a release-policy change. Documented review requirements and the fail-closed readiness renderer remain in force; no account plan, visibility or protection settings were changed.

The promotion sequence uses the required automatically selected PR and lifecycle-push checks, with no blanket reruns, weakened assertions or dependency-age exemptions. Unchanged-source candidates reuse reviewed trees but still require fresh hosted candidate/push evidence. Repository job-duration observations do not establish an account billing balance.

Before any new GO decision, complete the following existing acceptance requirements:

1. Bind the exact source, complete build inputs, Android artifacts and deployment/rollback target to one release ID; establish production signing and supported Android/iOS scope.
2. Complete genuine in-scope onboarding/consent/security, role/tenant denials, community and supported finance/Grow journeys, with persistence, independent approvals, audit and recovery evidence. Keep supplied partial reads and isolated rehearsals separate from live acceptance.
3. Establish approved provider settlement/reconciliation, governed limits/fees/rounding and custody arrangements, durable worker monitoring, alert/dead-letter handling and accountable support/on-call operations.
4. Restore the relevant hosted backup into an authorized isolated target and verify database/application recovery, with source/artifact correlation and an attributable operational review.
5. Complete the required independent legal/custody/privacy/security review and collect distinct attributable owner and independent-review approvals bound to that same release identity and exact artifacts. The assistant's source review does not create these human approvals.

The [machine-readable companion](2026-12-03-repository-reconciliation.json) retains full source hashes, workflow links, provider artifact identifiers, timestamps, APK identities and explicit limits. The dated [December 1 presentation checkpoint](2026-12-01-presentation-closeout.md) and all approved finance requirements remain historical evidence; this addendum does not silently overwrite them.
