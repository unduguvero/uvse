# Undugu Vero local workspace orchestration — design contract

**Product workspace parent:** The parent is not a Git repository. Its eight independent repositories are **uvse-api, uvse-design-tokens, uvse-mobile, uvse-nativekit, uvse-surfacekit, uvse-web, uvse-site, and uvse**. The separate ninth repository, `unduguvero-workspace`, is its sibling and owns parent configuration, orchestration, bootstrap and repository governance. The `uvse` repository is the documentation/coordination hub, not a deployed system. Retired generic surfacekit and undugufcms are not workspace roots.

**Mobile-only release priority:** [Binding scope](../readiness/mobile-only-launch-scope-2026-11-20.md). Keep all eight product repos available for review; prioritize verify-api, guarded verify-api-pg, verify-mobile and verify-nativekit. Web, the title-only unhosted site, SurfaceKit and broad token refresh checks are optional maintenance and must **not block mobile launch** unless they are discovered dependencies of a critical mobile operation. Do not turn root tooling work into a new application project.

## Canonical workspace management

The sibling [`unduguvero-workspace`](https://github.com/unduguvero/unduguvero-workspace)
repository is the sole canonical source for parent `AGENTS.md`, Makefile, VS Code
workspace, shareable workspace skills, configuration manifest and restoration.
Its `root-files/` directory is the source; `config/root-files-manifest.json` is
the single allowlist used by parity and recovery commands. Parent Make targets
delegate product documentation and readiness commands to this UVSE repository.

UVSE retains `check_docs.py`, `test_check_docs.py`, `readiness_report.py`,
`test_readiness_report.py`, the structured readiness ledger and all product
readiness evidence. The readiness renderer still reports production NO-GO;
workspace migration evidence is not product acceptance. Historical migration
reports are retained as originally recorded.

## Parent directory proposal

    unduguvero/
      Makefile                        # inspect and extend existing, never overwrite blindly
      unduguvero.code-workspace       # existing multi-root workspace
      AGENTS.md                       # root cross-repo ownership and safety
      .agents/skills/                 # workspace-specific review/QA playbooks
      .code-review-graph/             # only if actual installed tool requires this; do not invent config
      uvse-api/                       # independent Git repo, Python uv
      uvse-design-tokens/             # independent Git repo, Node/pnpm
      uvse-mobile/                    # independent Git repo, Node/pnpm/Expo
      uvse-nativekit/                 # independent Git repo, Node/pnpm
      uvse-surfacekit/                # independent Git repo, Node/pnpm
      uvse-web/                       # independent Git repo, Node/pnpm
      uvse-site/                      # independent Git repo, title-only Next.js scaffold
      uvse/                           # documentation/coordination repository

Sibling to this directory:

    unduguvero-workspace/              # independent management/configuration repository

## Verification before any root edit

- Read the actual parent Makefile, VS Code workspace file, AGENTS.md, any CLAUDE.md/CODEX.md, .agents/skills, current scripts, Git status of all children and any hidden code-review-graph configuration. If missing, create the smallest documented replacement. Preserve all existing user logic and settings.
- Check the **existing** command help/version of code-review-graph. API AGENTS.md documents graph update plus detect_changes_tool, get_review_context_tool, get_impact_radius_tool, get_affected_flows_tool, query_graph_tool, semantic_search_nodes_tool and architecture overview. These are tool contracts, **not proof that each CLI command is installed in this workspace**.
- Do not convert independent repos into a Git monorepo, share lockfiles, centralize node_modules, adopt old Django runtime, or auto-enable production integrations.
- Do not push from all repos via blanket recursive commands. Repo-specific commits and tests only.

## Required parent Make targets

| Target | Semantics | Restrictions |
| --- | --- | --- |
| help | List available targets, purpose and side effects | Default target; no writes |
| workspace-status | Print per-repo branch, dirty/untracked status, local and tracking SHA, ahead/behind, toolchain versions | Read-only, no implicit fetch if offline |
| workspace-fetch | Fetch origin metadata per repo with user confirmation for network operations | Never auto pull/merge/reset |
| workspace-config-check | Compare every manifest-approved parent file against management `root-files/` | Report paths only; no writes |
| workspace-restore-check / apply | Check parity or restore missing allowlisted files | Apply never overwrites conflicts or enters product repositories |
| workspace-audit-offline / fetch | Audit all nine repositories locally or with explicit ref fetch and live GitHub governance queries | Unavailable remote checks remain unknown; reports are private and sanitized |
| workspace-isolation-check | Check all nine identities/remotes, `_local`, Compose/Docker resources, configuration-derived ports, graph registration/index SHAs, ADB and Gradle state | No database queries, service startup, process termination, device cleanup or Docker cleanup |
| workspace-sync-check | Preflight clean main branches for fast-forward | No branch switches, reset, stash or merge of features |
| graph-check | Probe code-review-graph install, index location and freshness | Fail with useful guidance if missing |
| graph-update | Update code graph after source changes in selected repo/workspace | Never run automatic source edits |
| graph-impact | Show changed files, callers, contracts and tests using graph tools (or documented grep fallback) | Read-only |
| verify-api | Run API lock/lint/types/architecture/tests in authorized local mode | Full Postgres tests only with exact guarded disposable target |
| verify-mobile | Contracts, lint, types, unit tests, Expo/web exports | Do not trigger Android native builds implicitly |
| verify-nativekit | Package verify, packed consumer | No implicit artifact publication |
| verify-surfacekit | Contracts/lint/type/unit/consumers/Storybook/Astro as requested | Browser setup explicit |
| verify-tokens | Regenerate/check/contract and contrast | Respect separate pnpm version |
| verify-web | Install/lint/type/build and in-scope E2E | No implicit Studio writes/seed |
| verify-all-safe | Run only dry, non-mutating validation, sequential/capped concurrency | No provider calls, DB mutation or costly native builds |
| docs-check | Check Markdown links, frontmatter and status provenance under uvse/docs | No publish |
| readiness-report | Produce evidence ledger with source SHA, verified/unknown and blockers | Never produce optimistic percentage without evidence |

Each command must use the owning repo's pinned versions via corepack/uv, and must report command, exit code, relevant logs and repo SHA. A root Makefile cannot provide generic credentials for every app.

## Agents, skills and source graph

Root AGENTS.md should establish: exact repo ownership, FastAPI as domain authority, NativeKit vs SurfaceKit boundary, private KYC/finance redaction, no production secrets, no unapproved customer-fund movement, disposable DB-only mutations, evidence provenance, small PRs, deprecation rules and no silent branch resets. **Repo-specific AGENTS.md wins for local technical details.** Do not delete auto-generated Turborepo agent rule blocks.

The ten shareable root skills are sourced from management `root-files/.agents/skills/`; UVSE-specific skills remain under `.agents/skills/`. Keep these ownership boundaries and do not duplicate or install third-party skills blindly.

Code-review-graph:
1. Determine installed binary/MCP versions and supported repo inputs; inventory existing graph config.
2. Update graph per changed source root, not by indexing deleted/retired repos; record graph revision/commit references.
3. For each PR call risk/impact/context/affected-flow analysis; create an evidence mapping of route ↔ service ↔ schema ↔ UI ↔ test ↔ docs.
4. Treat graph results as **hints**, verify every claim against actual source. Never let graph-driven agents write production secrets or execute unreviewed commands.
5. Set execution caps on the 16-GiB workstation: sequential Gradle/Expo native builds, avoid multiple concurrent Vite/Next builds, bounded pytest worker count and Docker isolation; do not assume unlimited memory.

## Local-main confirmation (safe)

    cd <product-workspace-root>
    for repo in uvse-api uvse-design-tokens uvse-mobile uvse-nativekit uvse-surfacekit uvse-web uvse-site uvse; do
      printf '\n=== %s ===\n' "$repo"
      git -C "$repo" status -sb
      git -C "$repo" rev-parse --abbrev-ref HEAD
      git -C "$repo" rev-parse HEAD
      git -C "$repo" rev-parse refs/remotes/origin/main
      git -C "$repo" rev-list --left-right --count main...origin/main
    done

A clean output and 0 0 divergence **after explicit fetch** establish parity. If a repo is ahead/behind, investigate; never reset or force-push. All eight product repositories already have local checkouts; do not clone another copy.

## Safety and secrets

Do not copy .env files, access tokens, signing keys, TOTP seeds, recovery codes, Wallet PINs, private KYC or personal screenshots into reports, Git, code graph, prompts or test fixtures. Never point test code at prod or reuse uvse_e2e for destructive pytest. Explicitly require approval for production migrations, role changes, external payments and deletes. The parent workspace is coordination tooling, not an authorization backdoor.
