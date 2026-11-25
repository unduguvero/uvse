---
title: Multi-Repository Workspace Integration
description: Integrate docs, control center, workspace Make targets and code-review-graph without forming a monorepo.
---

> **Current seven-repository topology (owner verified 24 November):** [Local workspace orchestration and agents](../workspace/local-orchestration-and-agents.md). Keep **uvse-api, uvse-design-tokens, uvse-mobile, uvse-nativekit, uvse-surfacekit, uvse-web, and uvse** as independent sibling repositories under `/home/mianni/Projects/unduguvero`. Generic surfacekit and undugufcms are retired and must not be active roots. The planned apps and services shown below are not deployed systems.

# Workspace integration, Makefile and code-review-graph

## Actual and planned workspace layout

    /home/mianni/Projects/unduguvero/
      uvse/                    # Docs baseline in docs/; apps/services are future
        docs/                  # Current canonical architecture and operations Markdown
        apps/control-center/   # PLANNED Next.js console
        apps/docs/             # PLANNED Astro/Starlight site
        services/operations-mcp/  # PLANNED authenticated MCP
        packages/contracts/    # PLANNED shared control-plane contracts
      uvse-api/                # Independent FastAPI domain backend
      uvse-web/                # Independent Next.js Admin, Client, Studio
      uvse-mobile/             # Independent Expo Admin, Client
      uvse-nativekit/          # Independent React Native UI package
      uvse-surfacekit/         # React web library, latest GitHub main f13b024 (earlier accepted 82f3ee2)
      uvse-design-tokens/      # Independent token foundation
      unduguvero.code-workspace  # Local multi-root file

Keep separate Git histories, locks, package managers, secrets and release pipelines. Do not run recursive cross-repository Git mutations without review. The owner verified all seven repositories were synchronized with `origin/main` at the 24 November migration baseline. Current local feature branches may contain later migration work; inspect exact HEADs and branch status before any integration.

## Sources of truth

- Cross-repo architecture and implementation roadmap: **uvse/docs/**.
- API business rules, identity and schema migrations: **uvse-api**, verified OpenAPI and runtime tests.
- Web/mobile component behavior: the respective owning repositories.
- Actual PR/CI/commits: GitHub or the owning build systems.
- Readiness, incident and evidence records: future private operational database + protected object storage, not untrusted Markdown state.
- Historical Django code: review-only; do not connect new consumers to it.

## Future Makefile targets (not implemented)

    make docs-check
    make docs-build
    make workspace-audit
    make mcp-check
    make readiness-check
    make evidence-validate
    make release-report

Scaffold the corresponding scripts, manifests and tests **before** advertising these as working commands. Once Starlight is scaffolded, explicitly configure how docs/ is ingested and how private/static content is delivered. Do not silently move the canonical source.

## Code-review-graph integration

A read-first graph should map a change to owning repo, documentation, OpenAPI operations, UI exports, authorization policy, GitHub issues/PRs, tests, screenshots and readiness gates. Proposed edges: documents, implements, calls, depends_on, tests, evidence_for, blocks, supersedes, owned_by. Pin exact commit SHAs for reproducible evidence. A linked PR does **not** imply a requirement passed.

## Agent and security rules

- Read scoped repo architecture/AGENTS before changing code; use dedicated branches for cross-repo work.
- Never claim tests, device captures or approvals happened without evidence.
- Avoid storing credentials, raw personal documents, TOTP seeds or sensitive screenshots in Git.
- Finance and IAM write actions require FastAPI reauthorization and recorded actor scope.
- Do not treat SurfaceKit PR #2's merged status as publication to a package registry.
- Keep the obsolete Django description in uvse-web visible as a **known conflict**, not adopted truth.

## Builds and acceptance

Use each repository's pinned Node/pnpm or Python toolchain, isolate node_modules and local credentials. The SurfaceKit main package has passed isolated Next/Vite/Astro tests; uvse-web and the future Control Center still need app-level integrations. CI and private-doc access gates remain to be implemented in this hub.

