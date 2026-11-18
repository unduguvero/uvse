---
title: UVSE Engineering & Operations Hub
description: Source-controlled architecture, evidence rules, training and implementation readiness.
---

# UVSE Engineering & Operations Hub

**Documentation status:** available in Git at uvse/docs. **Control Center, Starlight site and MCP are proposed**, not running applications created by these documents. **Overall production decision: NO-GO.** [Full eight-repository main-branch audit](status/workspace-main-audit-2026-11-18.md).

SurfaceKit is a verified browser UI foundation, merged to main on 18 November 2026, with 212 unit, 12 consumer, 306 Storybook browser and five Astro/Starlight acceptance checks passed locally. No immutable package release or production deployment is attested by that result.

## Start here

- [Current repository status and evidence](status/current-state-2026-11-18.md)
- [Architecture and frameworks](architecture/platform-and-frameworks.md)
- [SurfaceKit migration and remaining gates](architecture/surfacekit-migration.md)
- [Multi-root workspace guidance](architecture/workspace-integration.md)
- [MCP authorization and policy](operations/mcp-security.md)
- [Evidence Studio](evidence/evidence-studio.md)
- [Health and incidents](operations/health-and-observability.md)
- [Training manuals](knowledge/training-manuals.md)
- [Opportunity/issue workflow](delivery/opportunities-and-issues.md)
- [Production readiness](readiness/control-center.md)
- [Milestones and acceptance](delivery/implementation-roadmap.md)
- [Master implementation prompt](UVSE_MASTER_IMPLEMENTATION_PROMPT.md)

> **Security:** Private docs, search indexes, screenshots and finance/member records require explicit access controls before any Starlight public deployment. Markdown does not implement privacy, auth or telemetry by itself.

The source content began in an Astro/Starlight-oriented pack. Its canonical location is now docs/. A future apps/docs app must explicitly configure its content ingestion and links.

