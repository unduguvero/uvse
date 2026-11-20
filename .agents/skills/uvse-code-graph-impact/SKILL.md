# UVSE code-review-graph change-impact skill

Use before making cross-layer or cross-repository changes and after code moves.

- Detect actual local code-review-graph installation, version and supported tools. Do not assume an MCP tool is available just because API AGENTS.md lists it.
- Index only six active repositories and optional uvse docs. Exclude retired generic surfacekit, deprecated Django, vendor tarballs, .env, secrets, node_modules, _local private evidence and compiled outputs.
- After source changes update the graph using the installed documented command (API AGENTS.md mentions code-review-graph update), then inspect risk via detect_changes_tool, get_review_context_tool, get_impact_radius_tool, get_affected_flows_tool, query_graph_tool, semantic_search_nodes_tool where installed.
- Trace route → service → policy → model/migration → OpenAPI → Mobile/Web consumers → tests → documentation. Check every suggested impact in actual source.
- Use code graph for discovery and report only, never arbitrary auto-refactor on a privileged or production system.
- Report graph freshness, repo SHA, impacted flows, missing edges, identified tests and false positives before implementing.
