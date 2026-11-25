# Workspace Migration Cleanup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reconcile active workspace configuration and repository metadata with the completed November 24 migration while preserving application state, historical evidence and production NO-GO.

**Architecture:** Keep the six source repositories and UVSE documentation hub independent. Use local feature branches, the installed Node/pnpm pins, explicit repository ownership and a guarded read-only check of the reusable E2E database; synchronize workspace templates and local configuration without touching unrelated accounts or global tool defaults.

**Tech Stack:** Git, GitHub CLI wrapper, SSH, Make, VS Code multi-root workspace, Node.js 24.22.3, Corepack/pnpm 12.21.0, Python/uv, Expo, Gradle, Docker/PostgreSQL, code-review-graph.

**Spec:** User request and attached migration report, November 24, 2026.

## Global Constraints

- Keep all seven repositories independent and preserve commit history and implementation progress.
- Keep Node.js 24.22.3 and pnpm 12.21.0 where compatible; retain existing dependency versions and frozen lockfiles.
- Do not change global workstation defaults or access/print credentials, private KYC, account data or local secrets.
- Use `gh-unduguvero` for authenticated GitHub CLI operations and the `github-unduguvero` SSH identity for Git remotes.
- Never reset, reseed, migrate or remove the reusable `uvse_e2e` database or its volume; read it only in a read-only transaction.
- Preserve dated historical records, private local evidence and the mobile-only production NO-GO decision.
- Finish all source and automated checks before any Android device E2E work.

## Review Focus

- Historical path references in reports/logs must remain distinguishable from active configuration; verify active configuration and an explicit historical allowlist.
- Changing package-manager pins may refresh the lockfile's dedicated pnpm metadata and integrity; verify application catalogs/importers/snapshots remain unchanged and a second frozen install leaves each lockfile unchanged.
- KYC, consent, finance and onboarding boundaries must remain unchanged; review all source diffs for behavior changes.
- Reusable E2E data must remain byte-for-byte unchanged; restrict inspection to read-only SQL and aggregate counts.
- GitHub access must stay on the Undugu Vero account; verify the wrapper account and repository access before authenticated operations.

---

### Task 1: Workspace root and canonical templates

**Files:**
- Modify: parent `AGENTS.md`, `Makefile`, `unduguvero.code-workspace` (outside Git)
- Modify: `tooling/workspace/AGENTS.example.md`, `Makefile.example`, `README.md`
- Rename and modify: `tooling/workspace/undugu-vero.code-workspace.example` → `tooling/workspace/unduguvero.code-workspace.example`
- Modify: `~/.codex/config.toml` workspace project and graph-server paths

- [x] Update active workspace paths, seven-repository ownership, Node/pnpm pins, GitHub account isolation and existing safe commands in the parent configuration.
- [x] Synchronize the parent files with the reviewed canonical templates and validate JSON/TOML syntax plus template parity.
- [x] Add explicit `workspace-doctor`, `auth-check` and active stale-reference checks while preserving existing Make targets and database guards.
- [x] Keep VS Code build/dev tasks inside the selected repo Node pin and keep API pytest unset from the reusable E2E database.

### Task 2: JavaScript toolchain and CI alignment

**Files:**
- Modify: `uvse-web/package.json`, `uvse-web/.nvmrc`
- Modify: `uvse-mobile/package.json`, `uvse-mobile/.nvmrc`
- Modify: `uvse-mobile/.github/workflows/mobile-ci.yml`
- Modify: `uvse-nativekit/package.json`, `uvse-nativekit/.nvmrc`, `uvse-nativekit/.github/workflows/verify.yml`, `uvse-nativekit/scripts/verify-packed-consumer.mjs`
- Modify: `uvse-surfacekit/.nvmrc`, `uvse-surfacekit/.github/workflows/verify.yml`
- Modify: `uvse-design-tokens/package.json`, `uvse-design-tokens/.nvmrc`

- [x] Pin supported repositories to Node 24.22.3 and pnpm 12.21.0; keep compatible engine ranges and application dependencies unchanged.
- [x] Make CI select the exact Node file pin where a workflow currently selects only Node 24.
- [x] Run frozen installs; retain only pnpm's package-manager metadata/integrity refresh and verify a subsequent frozen install is lockfile-stable.

### Task 3: Repository URLs and active source configuration

**Files:**
- Modify current repository URLs and active workspace paths in UVSE README/docs/status/roadmap/master prompt and templates.
- Modify active repository documentation in API, Web, Mobile, NativeKit, SurfaceKit and Design Tokens.
- Modify: `uvse-api/docs/architecture/planned-domains.json`
- Modify: `uvse-nativekit/packages/nativekit/src/theme/uvse-brand.ts`
- Modify: `uvse-design-tokens/scripts/create-github-repo.sh`
- Add: `tooling/workspace/check_docs.py` and `test_check_docs.py` to restore the existing docs-check gate

- [x] Point active links, target repository fields, scripts and source references at the transferred `unduguvero` repositories and current SSH alias.
- [x] Preserve retired Django/generic SurfaceKit references and dated migration/evidence records where they describe historical state.
- [x] Keep published package names and contracts unchanged; validate structured JSON and shell syntax, and pass `make docs-check`.

### Task 4: Agents, skills, MCP and local private configuration

**Files:**
- Modify: `uvse/AGENTS.md`, `uvse-api/AGENTS.md`, `uvse-mobile/AGENTS.md`, `uvse-nativekit/AGENTS.md`, `uvse-surfacekit/AGENTS.md`, `uvse-design-tokens/AGENTS.md`; add `uvse-web/AGENTS.md`.
- Modify: the ten parent workspace skills under `.agents/skills/` and relevant UVSE skills.
- Modify: active local runtime scripts in shared `_local`; preserve logs, screenshots, generated fixtures and migration backups.
- Modify: `~/.codex/config.toml`; inspect VS Code MCP configuration without changing unrelated global servers.

- [x] Add the shared account, path and toolchain rules without removing specialized domain guidance or Turborepo-managed text.
- [x] Repair only active private script/config paths and report sanitized file-level findings.
- [x] Verify the dedicated GitHub wrapper is used by all authenticated workspace scripts and skills.

### Task 5: Graph, PostgreSQL and environment verification

**Files:**
- Modify: workspace orchestration targets and documentation as needed.

- [x] Register all seven replacement checkout paths, verify each replacement, then remove only obsolete Undugu Vero graph registrations.
- [x] Refresh each repository graph and verify current commit/index state and graph impact output.
- [x] Confirm PostgreSQL container health and inspect aggregate existing E2E data in a `READ ONLY` transaction; do not run login/refresh flows, seeds or writes.
- [x] Verify installed Node/pnpm/Expo/Gradle/JDK resolution using local repo pins without changing workstation defaults.

### Task 6: Documentation, automated checks and handoff

**Files:**
- Create: `docs/reports/workspace-migration-completion-2026-11-24.md`
- Modify: status snapshot, feature matrix, implementation roadmap and current master prompt.
- Regenerate: `docs/FILE_MANIFEST.json` only if its documented generator/source is available and the manifest is derived.

- [x] Run docs checks and the appropriate API, Mobile, NativeKit, SurfaceKit, token and Web checks sequentially.
- [x] Audit workflows, package metadata, publishing/container/deployment configuration and GitHub permissions; record external/manual blockers without changing account settings.
- [x] Complete the workspace-wide stale-reference check, then perform the final Android smoke on a no-wipe API 37 emulator; the locked physical handset remains unverified.
- [ ] Record exact branches, SHAs, test outcomes, graph/database evidence, local-only changes and unresolved gates; synchronize authorized repository changes with `main` without force-pushing.
