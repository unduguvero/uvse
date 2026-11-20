# UVSE workspace audit skill

Use before changing workspace topology, root Makefile, Git branches, AGENTS, skills or code-review-graph.

1. Discover six active checkouts and optional uvse; inspect actual local parent files and repo AGENTS.
2. Collect local branch/HEAD, origin/main, divergence, untracked/dirty work, toolchain pins and guarded DB/test settings without logging secrets.
3. Detect and verify code-review-graph installation and supported update/query tools; never invent commands. If missing, use safe rg/static dependency mapping.
4. Reconcile owner, API route, UI consumer, migration, negative tests, docs and release evidence.
5. Produce source-linked gap matrix and smallest safe next task; do not mutate source until approved.

Forbidden: git reset/clean/force-push, destructive DB commands, real provider actions, staging->prod credential copying and replacing existing parent files without review.

Evidence: timestamp, repo SHA/branch, detected tools, all checks and unknowns.
