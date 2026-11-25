# UVSE workspace audit skill

Use before changing workspace topology, root Makefile, Git branches, AGENTS, skills or code-review-graph.

1. Discover all seven local checkouts (six source repositories plus the `uvse` coordination hub); inspect actual local parent files and repo AGENTS.
2. Collect local branch/HEAD, origin/main, divergence, untracked/dirty work, toolchain pins and guarded DB/test settings without logging secrets.
3. Detect and verify code-review-graph installation and supported update/query tools; never invent commands. If missing, use safe rg/static dependency mapping.
4. Reconcile owner, API route, UI consumer, migration, negative tests, docs and release evidence.
5. Produce source-linked gap matrix and smallest safe next task; do not mutate source until approved.

Forbidden: git reset/clean/force-push, destructive DB commands, real provider actions, staging->prod credential copying and replacing existing parent files without review.

Evidence: timestamp, repo SHA/branch, detected tools, all checks and unknowns.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
