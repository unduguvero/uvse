---
title: Operations MCP Gateway and Security
description: Typed, scoped and auditable UVSE operations without role impersonation or credential forwarding.
---

> **Milestone sequencing (20 November):** The MCP gateway remains **planned**. The [production execution plan](../delivery/production-execution-plan-2026-11-20.md) prioritizes verifying FastAPI business/community/finance operations and secure Web/Mobile clients before privileged MCP tooling. Do not implement MCP as a shortcut to domain authorization or payments. Overall production remains **NO-GO**.

# UVSE Operations MCP gateway

**Implementation status:** proposed independent service; this repository's documents do not create a working MCP endpoint.

## Mission and security boundary

Provide selected low-risk engineering and business tools through a **platform-admin-only coordination interface**, while domain authority stays in uvse-api. A platform operator **does not inherit** Branch Admin, CBO Admin, Group Leader or Member transaction permissions. Actual actor, role, organization, resource and environment must be enforced both at gateway and at FastAPI.

## Planned deployment

- uvse/apps/control-center: protected Next.js BFF, review/confirm UX; no privileged tokens in browser bundles.
- uvse/services/operations-mcp: versioned allowlisted tools, transport authentication, authorization and audit.
- uvse-api: domain endpoint permissions, consent, tenancy, state machines, idempotency and persistent audit.
- Separate restricted control-plane records: tool catalog, approvals, action previews, evidence pointers and readiness.
- Approved external adapters: GitHub/CI, telemetry, private object storage, deployment APIs.
- No dependency on deprecated Django runtime.

Use the current standards-based MCP transport and authorization specification at implementation time. Validate token audience, expiry, revocation and resource binding; prevent token forwarding, SSRF, tool-output prompt injection, unsafe fetches and cross-environment credentials.

## Read-only tools (proposed registry)

- community.list_cbos, community.get_group, community.list_members — scoped and field-filtered.
- finance.get_wallet_summary, finance.list_transactions — redacted and restricted by role.
- platform.get_tenant_health, platform.list_jobs, platform.list_audit_events — least-privilege access.
- dev.get_repo_status, dev.get_pr, dev.list_ci_failures — require exact repo and reference.
- evidence.search, docs.search, health.summary, readiness.list_gates — traceable source and freshness.

Even read tools require authentication, rate limits, tenant filtering and sensitive-access audit.

## Permitted write-tool patterns (only after approval)

- community.prepare_group_creation and community.execute_group_creation through authorized API operations.
- notifications.prepare_retry and notifications.retry_delivery with idempotency and limits.
- evidence.upload_manifest, docs.propose_revision, issues.prepare_from_evidence, pipeline.submit_approved_issue.
- finance.prepare_transfer — **never** treat an MCP preview or console click as the actual wallet approval. Execution requires domain policy, ledger and lawful approving actor.

**Deny by default:** arbitrary SQL, arbitrary shell, unconstrained network fetch, code execution, token minting, production secret retrieval, admin impersonation, freeform finance operations, or tools inferred directly from all OpenAPI endpoints.

## Authorization and execution protocol

1. Platform Admin signs into the trusted UVSE console using established identity/MFA.
2. Gateway establishes actor identity, verified client, environment, current role, tenant and resource scope.
3. A typed prepare call creates an operation preview showing exact resources, before/after, funds/fees, effects, irreversibility and policy outcome.
4. Human confirms; required role holder performs **fresh step-up via their legitimate existing UI**, not by giving credentials to an assistant. Console entry alone is insufficient.
5. Identity layer issues a short-lived, one-use proof bound to **tool ID/version, canonical argument hash, actor, scope, environment, operation ID and expiry**.
6. Gateway validates proof then requests the specific FastAPI operation; API **re-evaluates permissions, tenant, policy, state and idempotency**.
7. Record outcome, correlation ID and evidence references. Verify persisted result, not just HTTP or tool-call success.

Financial transaction requests/approvals remain separately governed by the approved financial state machine. No destination approval should be invented for eligible Group-to-CBO policy if not required by real API.

## Risk tiers

| Tier | Examples | Required controls |
| --- | --- | --- |
| Scoped read | healthy summaries, non-sensitive lists | client identity, tenant scope, field filters, audit and rate limits |
| Routine write | validated metadata update, delivery retry | schema validation, preview, actor permission, confirmation, idempotency |
| Privileged write | membership role changes, approvals, transfers | fresh specific authorization, role separation, policy and audit |
| Critical ops | credentials, deployments, disaster recovery | separate privileged workflow and human security signoff, not generic MCP |

## Required audit event

    operation_id, tool_id, tool_version, actor_id, approved_by,
    active_role, tenant_id, resource_ids, environment,
    arguments_hash, policy_id, decision, requested_at, executed_at,
    result, correlation_id, evidence_refs

Do not log passwords, recovery codes, TOTP, full KYC or raw financial payloads. Use append-only, access-controlled audit and defined retention.

## Adversarial acceptance

Unapproved OpenAPI routes cannot be exposed as tools; tenant/CBO escalation is blocked; console user cannot impersonate business roles; TOTP and wallet PIN are never tool inputs/logs; exact-argument proofs cannot be replayed or reused after mutation; retries are idempotent; prompt-injected documents cannot drive tools; staging and production are separated; transport auth, revocation, auditing, redaction and incident response are verified.

## References

- [MCP authorization specification](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) — verify current supported standard before deployment.
- [OWASP guidance for LLM applications](https://genai.owasp.org/).

