# Readiness Reporting Implementation Plan

> **Execution:** Native implementation in the existing clean UVSE checkout. No extra worktree. The user explicitly requested implementation, automated tests, PR, merge, main synchronization and graph refresh.

**Goal:** Add a structured, validated and permanently maintainable readiness report while preserving the documented mobile-only production NO-GO.

**Architecture:** Standard-library Python renderer reads one versioned JSON ledger. Evidence rows cite dated UVSE documents and exact source repository SHAs. Output is text by default or Markdown on request. It validates GO prerequisites but does not infer readiness from successful report generation.

**Spec:** `docs/superpowers/specs/2026-11-25-readiness-reporting-design.md`

## Global constraints

- Keep all seven repositories independent; modify product source only in the UVSE coordination repository.
- Preserve six source repos plus the UVSE coordination hub, current mobile-only scope, optional KYC, privacy controls and NO-GO.
- Use `gh-unduguvero`; preserve Naneware work, current repo state and global tool defaults.
- Never write to, migrate, seed or reset reusable `uvse_e2e`; retain the recorded read-only preservation evidence.
- Keep parent Makefile behavior unless inspection shows a necessary change. Its existing `docs-check` discovers all workspace `test_*.py` tests.
- Don't represent a successful report, debug APK, empty sign-in screen, or prior test report as product acceptance.

## File map

- Create `tooling/workspace/readiness_report.py`: load/validate JSON; render text and Markdown; optional output file.
- Create `tooling/workspace/test_readiness_report.py`: schema, evidence, status preservation, GO guard, rendering and CLI tests.
- Create `docs/status/readiness-evidence-2026-11-25.json`: current evidence ledger and migration/environment baseline.
- Modify `tooling/workspace/README.md`, `tooling/workspace/AGENTS.example.md`, UVSE `AGENTS.md`, parent `AGENTS.md`, and `.agents/skills/uvse-production-release/SKILL.md` with upkeep and safety rules.
- Update `docs/status/production-audit-2026-11-20.md`, `docs/status/feature-matrix-2026-11-20.md`, `docs/delivery/implementation-roadmap.md`, and `docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md` consistently.
- Add `docs/reports/readiness-renderer-migration-audit-2026-11-25.md` with 21 individually evidenced migration/report checks and zero failures.
- Do not change the parent root Makefile: its existing readiness target points at the renderer and docs-check automatically discovers the new test file.

## Review focus

- GO must fail closed without a shared release ID, SHA-256 artifact digest(s), full source SHAs for all gate owners, named owner and independent-review evidence bound to the same release ID, and dates no later than `as_of`.
- Missing/invalid evidence references, future-dated evidence, and stale/malformed repository SHAs must not be silently accepted.
- `pending`, `blocked`, `deferred`, and `unverified` must remain explicit in both outputs.
- Optional KYC and optional avatar selection must not become mandatory activation requirements.
- Markdown links must resolve from the actual output path; deferred Web/hub work and migration/environment checks must not affect the mobile product gate count.

## Tasks

### Task 1: Renderer contract tests

**Files:** Create `tooling/workspace/test_readiness_report.py`.

Write tests first for loading the default ledger, rendering both formats, status visibility, evidence references, invalid status/data rejection, strict GO prerequisites, and CLI output behavior. Run the focused test module before creating the renderer; it must fail because the module is missing.

**Expected interface:** `load_readiness_data(path, repo_root)`, `validate_readiness_data(data, repo_root)`, `render_report(data, format)`, and `main(argv)`.

### Task 2: Renderer and evidence ledger

**Files:** Create `tooling/workspace/readiness_report.py` and `docs/status/readiness-evidence-2026-11-25.json`.

Implement only the contract pinned by Task 1. Validate required fields, allowed statuses, duplicate/missing IDs, known owning repositories, local evidence documents, 40-character repository SHAs, snapshot dates, and the GO release/artifact/owner/reviewer bindings. Render the ledger decision without upgrading it. Support `--format text|markdown`, `--data`, and optional `--output`; default invocation prints text to stdout. Markdown output must remain in the repository for links to resolve; stdout Markdown uses `docs/status/`. Run focused tests after implementation.

### Task 3: Readiness baseline accuracy

Populate required mobile launch gates from current UVSE scope/status docs and the migration completion report. Include exact main SHAs and label report-backed tests as previously reported evidence. Record workspace migration and database preservation separately from product gates. Include explicit deferred and blocked entries and remaining proof for each open gate. Run `make readiness-report` and inspect the complete output.

### Task 4: Guidance and migration audit

Update the production-release skill, UVSE and parent AGENTS instructions, workspace tooling README and the four canonical status/planning documents. Preserve source dates and add a 21-item migration evidence audit with evidence citations. Synchronize the parent AGENTS from its canonical example after inspecting the current file. Run the focused renderer tests and `make docs-check`.

### Task 5: Final verification and delivery

Run `make readiness-report`, the complete `make docs-check`, workspace config/stale checks, `git diff --check`, and an affected UVSE graph impact/update/check. Review the migration report's app verification and read-only database-preservation evidence against the 21-item audit. Commit, push via the configured SSH identity, open a PR using `gh-unduguvero`, merge under the user's explicit authorization, fast-forward local main, then refresh and check the UVSE graph. Report exact commands, counts, SHAs, PR/merge details and any gates that remain open.
