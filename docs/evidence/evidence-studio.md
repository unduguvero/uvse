---
title: Evidence Studio and Screenshot Management
description: Govern screenshots, recordings and test artifacts as traceable release evidence.
---

> **20 November status:** Evidence Studio remains proposed. For immediate production completion, capture source/role/tenant/DB and UI test evidence in approved ignored local directories and protected archives; do not block correct Community/Finance implementation on a new gallery. See [execution plan](../delivery/production-execution-plan-2026-11-20.md). Avoid screenshots of secrets/KYC/private wallet records.

# Evidence Studio and screenshot management

**Implementation status:** proposed; no protected Evidence Studio service is installed by this documentation change.

## Goals

Search, compare, annotate and audit actual screenshots, recordings, Playwright tests, API results and CI artifacts connected to releases, routes, roles, devices, GitHub issues/PRs and readiness gates. A visual screen **never by itself proves persisted finance, membership or IAM state**. Separate verified evidence from reference/mock marketing images.

## Capture sources

- Approved physical-device/tablet/desktop captures with device model, OS, viewport, role, theme, network and app build.
- Authenticated Playwright screen captures with test run, commit SHA, route, theme and test persona.
- CI visual regressions and regression baselines.
- Sanitized logs, incidents and API verification output.
- Reference designs clearly labeled reference or prototype, not implementation.

## Required workflow

1. Upload or select source evidence into private storage; record checksum and provenance.
2. Classify by repo, app, route/screen ID, role, device, release, test, environment, reviewer and status.
3. Offer secured gallery, zoom, crop, region/arrow/text annotations, comments and before/after overlays.
4. Link an annotated region to a proposed issue, acceptance test, owner and GitHub branch/PR.
5. Retain immutable originals; edits generate separately versioned derivatives.
6. Mark stale/superseded evidence when linked screen or release changes.
7. Only approved redacted images may enter training manuals or public artifacts.

## Proposed metadata contract

    id: ev_uuid
    kind: screenshot                   # or recording, log, ci_artifact, api_result
    capture_type: physical_device      # or browser_automated, manual, reference
    repository: miannilisso/uvse-mobile
    application: client
    screen_id: wallet-summary
    role: member
    environment: staging
    commit_sha: exact_immutable_sha
    release_id: exact_release
    device:
      platform: android
      model: verified_model
      os_version: verified_version
      viewport: width_x_height
    appearance: dark
    test_run_id: exact_run_id
    verified_outcome: pending
    storage_object_key: private_object_reference
    sha256: content_digest
    captured_at: timestamp
    reviewed_at: null
    reviewer_id: null
    redaction_status: pending
    linked_issue_ids: []
    linked_readiness_gates: []

This is a **schema example**, not an actual screenshot or live wallet record.

## Security and retention

Private immutable object storage for originals, scoped/expiring access URLs, server-side tenant and role checks, PostgreSQL metadata plus append-only audit, separate redacted derivatives and explicit retention/deletion policies. Never place raw KYC documents, personal identifiers, wallet details, password/TOTP or recovery seeds in Git, static search indexes or assistant prompts. Require tamper detection, checksum validation, permissions and deletion tests.

## Acceptance gates

Screenshots have reproducible context; annotations do not mutate originals; a capture can open a scoped GitHub triage issue; before/after, build, retest and API outcome are traceable; private access, redaction, retention and signed-URL expiry tests pass.

