---
title: System Documentation and Training Manuals
description: Versioned and verified UVSE reference and role-specific user guidance.
---

> **20 November functional priority:** Training must document **actual API-backed actions and correct errors**, not visual similarity to the old HTML screenshots. Screenshot parity is **deferred**; current Mobile uses NativeKit alpha.8. See [role and feature matrix](../status/feature-matrix-2026-11-20.md). Private KYC/finance evidence requires redaction and access control.

# Documentation and role-specific training manuals

**Current status:** architecture and authoring policy in Markdown; automated manual generation, screenshot approval workflow and Starlight delivery remain planned. Current mobile evidence includes 139 hashed **HTML prototype reference states**, not 139 verified application screens; see the [18 November workspace audit](../status/workspace-main-audit-2026-11-18.md).

## Knowledge types

| Type | Owner/purpose | Examples |
| --- | --- | --- |
| Architecture | reviewed engineers | domain/data ownership, IAM, financial states |
| Operations | support and security | invitation recovery, email failures, incident/backup runbooks |
| Developer guides | engineering | onboarding, package installs, tests, API contracts, app builds |
| Role manuals | actual authorized role holders | membership, group creation, wallet, consent and notifications |
| Release notes | release owner | exact build, migrations, screenshots, known limitations and rollback |

## Governance

Draft -> technical/subject review -> validate on the **specific app version** -> approve -> publish -> monitor staleness. Each guide requires owner, reviewed_at, release_range, source_issue, evidence_refs, status, audience and visibility. Generated content is a draft until reviewed. Never replace real permissions or actions with inferred screen descriptions.

## Manual authoring workflow

1. Select role (Foundation Admin, Branch Admin, CBO Admin, Group Leader, Member) and authorized task.
2. Read the actual API policy and current app capability rather than using a remembered role matrix.
3. Attach approved, redacted, timestamped screenshots matching build, platform, persona and role.
4. Document prerequisites, form fields, expected success, validation, error cases, retry, support and rollback.
5. Test the procedure in the authorized UI; where applicable verify persisted API outcome.
6. Technical and role owner review; publish a versioned guide in the appropriate private docs build.
7. On API/screen/policy changes mark dependent manuals **needs review** and re-test.

## Role guide template

    ---
    title: Creating a Group
    role: cbo-admin
    app: admin-mobile
    version: TBD
    visibility: internal
    status: draft
    evidence_refs: []
    ---

    # Creating a Group
    ## Requirements and permissions
    ## Opening the right workspace
    ## Step-by-step procedure with approved screenshots
    ## Expected result
    ## Validation and records
    ## Common errors and recovery
    ## Accessibility notes
    ## Related guides and support

## Astro/Starlight direction

The **canonical sources are now uvse/docs/**. When apps/docs is scaffolded, configure a reviewed ingestion or migration to Starlight content collections and verify relative links, search and cross-reference resolution. Do not imply that simply importing the successful SurfaceKit/Starlight **test fixture** creates a hosted documentation service.

For interactive training examples, use SurfaceKit only in scoped React islands with client hydration and verified styling. Plain accessible Markdown and approved screenshots are preferable for printable manuals. Protect private HTML, JS, search indexes and assets behind authentication, or separate public/private builds.

## Acceptance

A role's instructions match actual authorization, screenshots are redacted and release-linked, every step is testable, Starlight search/links are accurate, no private index leaks, stale guides are flagged, exports preserve accessibility and captions.

