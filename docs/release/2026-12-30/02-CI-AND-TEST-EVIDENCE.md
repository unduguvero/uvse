# CI and test evidence

**Observed 30 December 2026.** Source identities and branch trees are in the [repository inventory](01-REPOSITORY-AND-BRANCH-INVENTORY.md). Private logs and JUnit files live in the owner-controlled closeout evidence directory.

| Source and run | Verified work | Limits |
| --- | --- | --- |
| API develop `c88cfa2f1f27b466ccec359bc1dd6aeccca6d492` | Classifier, static/unit, PG16 compatibility and full PG17 passed. The full PG17 log reports **1,936 passed, 30 subtests passed**. | Affected-only and explicit release-matrix jobs skipped. [GitHub run](https://github.com/unduguvero/uvse-api/actions/runs/52303584369) |
| API lineage `382743bd44074877b9b8cd62bbc9d3392606a251` | Lock, Ruff, format, mypy, Pyright and architecture passed. PG16 guarded compatibility passed **62 tests**. | The first local attempt hit the disposable database shared lock limit. A rerun with 512 per transaction reached 1,048 passing tests before yielding to the full hosted regression. |
| API safeguards `c4183ac0ed940b93cbaf4d48d9e92376b584f84d` | Lockfile unchanged, OpenAPI equality, Ruff, format, mypy, Pyright and import architecture passed. **71** focused PostgreSQL 16 tests passed. | Hosted PostgreSQL 16 compatibility and full PostgreSQL 17 regression passed **1,955 tests and 30 subtests**. The affected-only and explicit two-major release jobs skipped. Independent release review is open. [Exact candidate CI](https://github.com/unduguvero/uvse-api/actions/runs/52686320886) |
| Mobile develop `c480a1c7a6a4c645832ca1315a96f54c507d32bb` | Hosted quality passed. **304 Client** and **295 Admin** tests. | Android build job skipped and no APK artifact was published. [GitHub run](https://github.com/unduguvero/uvse-mobile/actions/runs/52303587380) |
| Mobile lineage `f5bfbf1e7d432a540e1b3c63dab09d24f78a5c67` | Frozen offline install, generated contract and Expo dependency checks, plus successful `ci:full` using matching local Turbo results. Admin 295, Client 304, API client 206, mobile runtime 111, auth 64, contract 4. Matching lint/typecheck and Expo web exports restored from cache. | Cache reuse and hosted tests do not confirm current native execution. |

Reproduction uses the candidate worktrees, Python 3.13 and `uv sync --locked --group dev` for API, and `fnm exec --using=24.22.3 -- corepack pnpm install --frozen-lockfile` followed by `corepack pnpm ci:full` under the same pin for Mobile. Run API `uv run --frozen python scripts/ci_test_selection.py run integration --workers 2` and `run full-regression --workers 3` with `UVSE_TEST_DATABASE_URL` set to the guarded `uvse_foundation_test` database on a new loopback PostgreSQL container.

GitHub Actions costs were not available. The December 28 API PG17 job logged 34 minutes and five seconds inside pytest. Existing workflow selectors already separate fast and expensive suites and CI remains enforced. Local artifact builds use the sequential bounded runner.

## Dependency audit

After NativeKit branch alignment, the existing high-severity production-dependency gate failed on both `develop` and `staging` at `745049dfb5018506ffae8a2b2a4f58e054f77845`. The affected copies were Build/Expo CLI dependency `node-forge` 1.4.3 and the `react-native-svg` selector dependency `domutils` 3.2.2. Mobile's December 28 lockfile used `node-forge` 1.4.2 and `domutils` 3.2.2 and its own production audit reported ten high findings. [NativeKit failed run](https://github.com/unduguvero/uvse-nativekit/actions/runs/52685930908)

The targeted dependency update uses `node-forge` 1.5.0 and `react-native-svg`'s `css-select` 7.0.0 with `domutils` 4.1.2. The pinned high-level production audit returned zero high/critical results on both candidate lockfiles. Four moderate results remain in NativeKit and nine in Mobile. [NativeKit PR #20](https://github.com/unduguvero/uvse-nativekit/pull/20) · [Forge patched range](https://github.com/advisories/GHSA-6jp5-wpxx-g65c) · [domutils patched range](https://github.com/advisories/GHSA-42h4-gpjh-8xhf)

The patched Mobile tree passed a full pinned local `ci:full` rerun and hosted quality. One local test timed out while Gradle was running. The focused rerun then passed all 15 tests, and the full rerun passed. The hosted Android job skipped. See the separately signed native build receipts. [Mobile CI](https://github.com/unduguvero/uvse-mobile/actions/runs/52689512065)

## Android Welcome accessibility follow-up

The shared Welcome description and account setup label now use the NativeKit foreground color. The patched Mobile source passed hosted quality on develop and staging. Focused local Client Welcome and Admin invitation suites initially timed out during Gradle load. Both passed after the build, with three Client tests and one Admin test. Current native build, install and compact-screen evidence is recorded separately. [Mobile PR #35](https://github.com/unduguvero/uvse-mobile/pull/35) · [Mobile staging PR #36](https://github.com/unduguvero/uvse-mobile/pull/36)
