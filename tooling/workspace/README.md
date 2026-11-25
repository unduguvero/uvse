# Parent workspace configuration

These tracked templates are the canonical configuration for the local parent workspace at `/home/mianni/Projects/unduguvero`. The parent directory is not a Git repository; its installed files are synchronized from these examples and checked by `workspace_config_audit.py`.

- [Makefile](Makefile.example) — seven-repository commands, pinned Node/pnpm execution, account verification and guarded test targets.
- [VS Code workspace](unduguvero.code-workspace.example) — the seven local repository folders, preserved editor settings and safe tasks.
- [Parent AGENTS.md](AGENTS.example.md) — repository ownership, KYC/privacy boundaries, toolchain pins and local verification rules.

## Production readiness report

The source of truth for the current mobile-only launch backlog is [`docs/status/readiness-evidence-2026-11-25.json`](../../docs/status/readiness-evidence-2026-11-25.json). It records the owning repositories, implementation state, acceptance evidence, remaining proof, source documents and exact repository SHAs for each gate. Repository ownership is not a human release approval. Update this ledger when verified evidence changes; do not edit generated report output as a second source of truth.

From the parent workspace root, run `make readiness-report` for the text report. Use the renderer's `--format markdown` option for a Markdown artifact, for example `python3 uvse/tooling/workspace/readiness_report.py --format markdown --output uvse/docs/status/readiness-current.md`. Markdown output files must remain inside the UVSE repository so evidence links can be resolved relative to their actual location; Markdown written to stdout assumes `docs/status/`. The command validates the ledger and prints its recorded decision; report generation does not execute acceptance tests or confer production readiness. Pending, blocked, deferred and unverified work must remain explicit. The renderer rejects GO unless all required launch gates cite a shared release identifier and exact source SHAs for their owner repositories, with separate owner and independent-review evidence bound to that release.

Workspace migration checks and the read-only `uvse_e2e` preservation record are shown separately from product gates. The existing root `docs-check` discovers every `tooling/workspace/test_*.py` test, including the readiness renderer tests.

## Synchronization

1. Inspect the existing parent files and workspace status before editing; preserve user settings and local data.
2. Update the tracked canonical examples first, then copy them into the parent workspace.
3. Run `make workspace-config-check` and `make workspace-stale-check` from the parent root.
4. Use `make auth-check` for authenticated GitHub checks; all CLI calls go through `gh-unduguvero`.
5. Use `fnm exec --using=24.22.3 -- corepack pnpm ...` for JavaScript commands. Do not alter global Node or pnpm defaults.

The root Makefile's `workspace-fetch` fetches refs only. `verify-api-pg` accepts only the explicitly confirmed disposable PostgreSQL target; the reusable `uvse_e2e` database remains read-only. No workspace target performs a merge, reset, provider action or deployment.

See [the workspace orchestration contract](../../docs/workspace/local-orchestration-and-agents.md) and [the mobile-only implementation prompt](../../docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md). Historical paths and run logs are retained as evidence and are not active configuration.
