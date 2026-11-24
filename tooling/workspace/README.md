# Parent workspace configuration

These tracked templates are the canonical configuration for the local parent workspace at `/home/mianni/Projects/unduguvero`. The parent directory is not a Git repository; its installed files are synchronized from these examples and checked by `workspace_config_audit.py`.

- [Makefile](Makefile.example) — seven-repository commands, pinned Node/pnpm execution, account verification and guarded test targets.
- [VS Code workspace](unduguvero.code-workspace.example) — the seven local repository folders, preserved editor settings and safe tasks.
- [Parent AGENTS.md](AGENTS.example.md) — repository ownership, KYC/privacy boundaries, toolchain pins and local verification rules.

## Synchronization

1. Inspect the existing parent files and workspace status before editing; preserve user settings and local data.
2. Update the tracked canonical examples first, then copy them into the parent workspace.
3. Run `make workspace-config-check` and `make workspace-stale-check` from the parent root.
4. Use `make auth-check` for authenticated GitHub checks; all CLI calls go through `gh-unduguvero`.
5. Use `fnm exec --using=24.22.3 -- corepack pnpm ...` for JavaScript commands. Do not alter global Node or pnpm defaults.

The root Makefile's `workspace-fetch` fetches refs only. `verify-api-pg` accepts only the explicitly confirmed disposable PostgreSQL target; the reusable `uvse_e2e` database remains read-only. No workspace target performs a merge, reset, provider action or deployment.

See [the workspace orchestration contract](../../docs/workspace/local-orchestration-and-agents.md) and [the mobile-only implementation prompt](../../docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md). Historical paths and run logs are retained as evidence and are not active configuration.
