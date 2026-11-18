---
title: Growth Opportunities and Visual Issue Pipeline
description: Convert UX defects, technical findings and opportunities into evidenced development work.
---

# Improvement and visual issue pipeline

**Status:** designed workflow; no UVSE Evidence Studio or automatic issue pipeline has been implemented by this documentation change. The completed SurfaceKit migration serves as a historical example of feature-branch, local verification and PR acceptance, not proof that this pipeline exists.

## Intake categories

Functional bug or security/authorization defect; UI spacing, theme, navigation, accessibility and visual polish; performance/reliability incident; DX/build issue; community/onboarding/finance opportunity; architecture change or technical debt.

## Evidence-to-release workflow

1. Attach an annotated screenshot or equivalent source record with privacy-safe provenance.
2. Record current/expected behavior, steps, route, account persona, role, environment, version, device, viewport, theme and observed time.
3. Map repository and component owner; label AI suggestions unverified until reviewed.
4. Correlate with existing incidents, duplicates and GitHub issues.
5. Human triage: approve/reject/defer, assign risk, owner, acceptance tests and dependencies.
6. Open an approved issue and separate PR in the correct independent repository.
7. Run targeted code/API tests, role permission checks, visual comparisons and CI when available.
8. Retest the original conditions, capture before/after, verify backend persistence for domain actions.
9. Update source documentation, impacted training manuals, release readiness and the issue record; close only after verification.

## Suggested record contract

    issue_id, title, description, category, priority, severity,
    impact, expected_behavior, actual_behavior, repro_steps,
    affected_role, repo, component, environment, release,
    screenshot_refs, trace_refs, owner, linked_prs, dependencies,
    acceptance_criteria, review_status, verified_at

## States and prioritization

**Intake -> Triage -> Scoped -> Approved -> Planned -> In progress -> Implemented -> Verification -> Verified -> Released**, with Blocked, Rejected, Deferred, Reopened and Unknown separate. Merging a PR is not a production release or successful issue retest.

Use transparent impact, confidence, effort and risk scoring; do not allow a simplistic priority formula to override financial/security risks or reviewer judgment.

## Integrations to implement

Evidence annotation gallery, GitHub issues/PRs, owning API contracts, code-review-graph, docs/manual staleness notifications, incident health signals, and authorization-bound MCP issue-proposal tools. No unrestricted production repository-writing agents.

## Acceptance

A redacted Android screenshot can become a scoped approved issue; before/after evidence and test/build data survive review; security issues cannot be misclassified as visual polish; rejected opportunities stay separate; no status upgrades without reviewer and release evidence.

