---
title: System Health, Observability and Incidents
description: Aggregate trustworthy cross-repository health with signal freshness and incident governance.
---

# System-wide health and observability

**Implementation status:** designed but not installed in uvse. No dashboard in this repository currently proves availability. The [18 November full workspace main audit](../status/workspace-main-audit-2026-11-18.md) confirms **UVSE production NO-GO**; do not paint local test results, source-backed mock screens, skipped PostgreSQL tests or unverified providers as live health.

## Principles

The future Control Center aggregates independently observed telemetry. A health response is not complete production readiness; stale input must become **unknown**, not silently healthy. Carry source, observed_at, freshness budget and environment through every status. Avoid unbounded storage of personal or financial logs.

## Service inventory

- uvse-api: process liveness and ready/dependency health, auth failures, 5xx, latency, migrations, domain error rates.
- PostgreSQL: connectivity, storage, locks, saturation, backup and **tested restoration**, replication if configured.
- Background workers and queues: worker heartbeats, outbox lag, retries, dead letters, scheduled jobs and timeouts; inventory actual queues before naming a runtime.
- uvse-web: Admin/Client/Studio availability, server exceptions, API integration and authenticated synthetic journeys.
- uvse-mobile: release crash reports, API errors, build/device coverage; devices do not have universal uptime.
- Resend email: queue age, provider acceptance vs actual delivery, bounce and complaint outcomes.
- M-Pesa and finance: callbacks, retry/idempotency, provider reachability, reconciliation mismatches and ledger invariants **when actually deployed**.
- uvse-surfacekit and NativeKit: published version, package consumer acceptance and downstream integrations, not HTTP uptime.
- CI/deployment/infrastructure: build/test provenance, TLS expiry, CPU/memory/storage, credentials rotation, backups and rollout status.

The mobile README reports finance flows while the API README contains historical "unavailable" descriptions. Verify actual endpoints, background services and M-Pesa result before adding green status cards.

## Data flow

    API / Web / Workers / PostgreSQL / Infrastructure
                    |
              probes and telemetry
                    |
           collector / monitored store
                    |
           alert and normalized summary
                    |
         UVSE health ingest (future)
                    |
           incidents -> approved issues

A standards-compatible collector (e.g. OpenTelemetry) and existing monitoring backend are preferred; do not store high-cardinality raw traces in the Control Center operational database.

## Health states

**healthy:** fresh measured evidence meets threshold.  
**degraded:** partial dependency failure / elevated latency/errors.  
**unhealthy:** validated critical failure.  
**unknown:** missing, stale or untrusted telemetry.  
**maintenance:** approved window; never a synonym for healthy.

Carry source, timestamp, thresholds and owner. Deduplicate alerts, track acknowledgement, severity, escalation, remediation, release correlation and postmortem; enforce redaction and retention.

## Incident process

Detect -> correlate with deployment and affected scopes -> issue incident -> assess severity and impact -> escalate -> read-only diagnosis -> authorized runbook -> confirm recovery via fresh measurement -> postmortem -> approved improvement issue -> release evidence. Never grant an AI agent broad production shell access as a shortcut.

## Acceptance

Stale signals cannot remain green; health versus release readiness are distinct; incidents support deduplication and review; member/finance data is redacted; monitoring credentials are restricted; recovery evidence proves the service is back, not merely that a command returned success.

