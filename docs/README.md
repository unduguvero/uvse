# UVSE documentation hub

> **New KYC requirement:** [National ID number + KRA PIN and certificate image/PDF](readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md). This extends the prior ID/passport upload matrix; full KRA number and certificate remain encrypted/reviewer-only. Mobile and API implementation are pending.

> **Current KYC requirement:** [Secure ID/passport PDF and image intake with Sanity review integration](readiness/kyc-national-id-passport-upload-2026-11-20.md). Raw national IDs must not go to ordinary Sanity dataset assets.

**Current source-based baseline:** [20 November 2026 audit](status/production-audit-2026-11-20.md). This folder contains reviewed Markdown documentation and implementation briefs, **not a deployed private documentation app**. The separate uvse repository is not yet cloned on the user's workstation.

**First-release priority: MOBILE-ONLY Client and Admin Expo apps backed by FastAPI. Web Admin/Client parity, Control Center, Starlight, MCP and SurfaceKit host adoption are deferred.** [Binding mobile launch scope](readiness/mobile-only-launch-scope-2026-11-20.md).

**Release decision: NO-GO.** Later test evidence (885 API PostgreSQL tests reported on 20 Nov) supersedes older 212/662 skip-based checkpoints **for that local run**, but does not replace legal, provider, operations or security approvals.

## Start here

1. **[Mobile-only launch scope and release gates](readiness/mobile-only-launch-scope-2026-11-20.md)**
1a. **[Full onboarding, Sanity-approved consent and profile avatar specification](readiness/mobile-onboarding-consent-avatar-2026-11-20.md)**
2. [Six active repositories and production blockers](status/production-audit-2026-11-20.md)
2. [Role and feature completeness matrix](status/feature-matrix-2026-11-20.md)
3. [Phased production execution and acceptance plan](delivery/production-execution-plan-2026-11-20.md)
4. [Codex full implementation prompt](UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md)
5. [Local Makefile/workspace/graph/agents/skills plan](workspace/local-orchestration-and-agents.md)

## Architecture, security and operations

- [Framework ownership: Next.js, Astro/Starlight, FastAPI, SurfaceKit, NativeKit](architecture/platform-and-frameworks.md)
- [SurfaceKit foundation and host migration](architecture/surfacekit-migration.md)
- [Workspace integration background](architecture/workspace-integration.md)
- [MCP gateway security design](operations/mcp-security.md)
- [Health, incident and worker monitoring](operations/health-and-observability.md)
- [Evidence Studio and privacy](evidence/evidence-studio.md)
- [Knowledge and role training manuals](knowledge/training-manuals.md)
- [Issues, opportunities and visual defects](delivery/opportunities-and-issues.md)
- [Readiness Control Center specification](readiness/control-center.md)
- [Previous milestone plan](delivery/implementation-roadmap.md)
- [Original master prompt — superseded](UVSE_MASTER_IMPLEMENTATION_PROMPT.md)

## Historical records

- [18 November workspace audit (historical eight-repo scope)](status/workspace-main-audit-2026-11-18.md)
- [18 November point-in-time state (historical)](status/current-state-2026-11-18.md)
- [Original ZIP-path provenance manifest](FILE_MANIFEST.json)

The generic SurfaceKit and undugufcms roots are **retired**. The current six source repositories still include **uvse-surfacekit**. The separate uvse coordination repo is optional additional local clone. Its operational services, Control Center, Starlight app and MCP remain planned, not implemented.

## Documentation governance

Preserve the older dated snapshots as evidence. Cite exact repository SHAs and source files for factual claims. Distinguish source code, recorded local tests, current-device acceptance, provider sandbox results and production release. The source-owned [API NO-GO](https://github.com/miannilisso/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md) controls until owners publish a newer approved decision.

Do not put secrets, KYC, personal wallets, staff credentials or private screenshots in Markdown, static sites or prompts. A future Starlight docs host must secure raw HTML, search indexes and assets, not just navigation.
