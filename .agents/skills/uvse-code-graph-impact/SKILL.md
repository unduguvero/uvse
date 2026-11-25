# UVSE code-review-graph change-impact skill

Use before making cross-layer or cross-repository changes and after code moves.

- Detect actual local code-review-graph installation, version and supported tools. Do not assume an MCP tool is available just because API AGENTS.md lists it.
- Index all seven local checkouts: six active source repositories plus the `uvse` coordination hub. Exclude retired generic surfacekit, deprecated Django, vendor tarballs, `.env`, secrets, `node_modules`, `_local` private evidence and compiled outputs.
- After source changes update the graph using the installed documented command (API AGENTS.md mentions code-review-graph update), then inspect risk via detect_changes_tool, get_review_context_tool, get_impact_radius_tool, get_affected_flows_tool, query_graph_tool, semantic_search_nodes_tool where installed.
- Trace route → service → policy → model/migration → OpenAPI → Mobile/Web consumers → tests → documentation. Check every suggested impact in actual source.
- Use code graph for discovery and report only, never arbitrary auto-refactor on a privileged or production system.
- Report graph freshness, repo SHA, impacted flows, missing edges, identified tests and false positives before implementing.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
