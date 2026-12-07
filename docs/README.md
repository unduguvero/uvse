# UVSE documentation hub

> **7 December 2026 audit status:** The [action register](audit/AUDIT_ACTION_REGISTER_2026-12-07.json) and [evidence record](audit/AUDIT_EVIDENCE_2026-12-07.json) are the current cross-repository closeout. Infrastructure #26, workspace #12, UVSE #15 and Mianni Docs #66 are merged; Mobile #12 remains open while Android CI completes. Production remains **NO-GO**; no production-signed candidate or physical-device acceptance was produced.

> **KYC implementation update (21 November 2026):** National ID and passport routes require their respective document number and evidence. KRA PIN and certificate are optional as a pair for either route; a supplied pair is manually verified by an authorized reviewer in the official KRA PIN Checker. API passed 955 tests with zero skips on guarded disposable PostgreSQL; Mobile and Studio checks passed. Current Samsung captures cover Welcome, sign-in forms and invitation Step 1 only, without credentials or KYC submission/review. KYC physical upload/review and independent security acceptance remain open. See the [identifier and KRA certificate specification](readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md).

> **KYC privacy boundary:** [Secure ID/passport PDF and image intake with Sanity review integration](readiness/kyc-national-id-passport-upload-2026-11-20.md). Raw identity files must not go to ordinary Sanity dataset assets; the current branch keeps encrypted files in FastAPI and uses scoped Studio access.

**Historical source-based baseline:** [20 November 2026 audit](status/production-audit-2026-11-20.md). This folder contains reviewed Markdown documentation and implementation briefs, **not a deployed private documentation app**. The current workspace has seven independent repository checkouts under `/home/mianni/Projects/unduguvero`.

**First-release priority: MOBILE-ONLY Client and Admin Expo apps backed by FastAPI. Web Admin/Client parity, Control Center, Starlight, MCP and SurfaceKit host adoption are deferred.** [Binding mobile launch scope](readiness/mobile-only-launch-scope-2026-11-20.md).

**Release decision: NO-GO.** The 21 Nov guarded-disposable-PostgreSQL API run passed 955 tests with zero skips, superseding earlier 885-test and 212/662 skipped-suite checkpoints for their respective code snapshots. Local tests do not replace legal, provider, operations, physical-device or independent-security acceptance.

## Start here

1. **[Mobile-only launch scope and release gates](readiness/mobile-only-launch-scope-2026-11-20.md)**
1a. **[Full onboarding, Sanity-approved consent and profile avatar specification](readiness/mobile-onboarding-consent-avatar-2026-11-20.md)**
2. [20 November source audit and production blockers](status/production-audit-2026-11-20.md)
2. [Role and feature completeness matrix](status/feature-matrix-2026-11-20.md)
3. [Phased production execution and acceptance plan](delivery/production-execution-plan-2026-11-20.md)
4. [Codex full implementation prompt](UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md)
5. [Local Makefile/workspace/graph/agents/skills plan](workspace/local-orchestration-and-agents.md)
6. [Workspace migration completion report (24–25 November)](reports/workspace-migration-completion-2026-11-24.md)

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

The generic SurfaceKit and undugufcms roots are **retired**. The six application/library repositories include **uvse-surfacekit**; `uvse` is the independent seventh documentation and coordination repository. Its operational services, Control Center, Starlight app and MCP remain planned, not implemented.

## Documentation governance

Preserve the older dated snapshots as evidence. Cite exact repository SHAs and source files for factual claims. Distinguish source code, recorded local tests, current-device acceptance, provider sandbox results and production release. The source-owned [API NO-GO](https://github.com/unduguvero/uvse-api/blob/main/docs/implementation/uvse-production-go-no-go.md) controls until owners publish a newer approved decision.

Do not put secrets, KYC, personal wallets, staff credentials or private screenshots in Markdown, static sites or prompts. A future Starlight docs host must secure raw HTML, search indexes and assets, not just navigation.
