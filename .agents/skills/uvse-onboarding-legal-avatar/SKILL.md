# UVSE mobile onboarding + Sanity consent + profile avatar skill

> **KYC number-and-certificate extension:** Read uvse/docs/readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md and `kyc-national-id-passport-upload-2026-11-20.md`. Require a National ID number with National ID evidence, or a passport number with passport evidence. KRA PIN and certificate are optional as a pair for either route: accept neither, require both when either is supplied, and require an authorized reviewer to manually check the official KRA PIN Checker. Never call KRA programmatically. Encrypt identifiers/files, restrict owner/reviewer access, test negative access and audit behavior, and never make optional KYC a hidden activation condition.

> **KYC-specific extension:** Read uvse/docs/readiness/kyc-national-id-passport-upload-2026-11-20.md. Enforce ID both-sides photo or one/two PDF rules, single passport photo/PDF, malformed-PDF security tests and secure backend-only or private Sanity Media Library reviewer workflow. KYC assets are not avatars; ordinary Sanity dataset CDN assets are never private by URL.

Use whenever touching invitation-based Client/Admin registration, legal documents, explicit acceptance, profile/avatar media, KYC and final account activation.

## Read first

- uvse/docs/readiness/mobile-onboarding-consent-avatar-2026-11-20.md (binding launch spec)
- uvse-api/src/uvse_api/domains/compliance/service.py and publish_file.py
- uvse-api/src/uvse_api/api/journeys/router.py, /contracts.py, and /completion.py
- uvse-api/src/uvse_api/domains/iam/profiles/ and integrations/private_storage/
- uvse-mobile/packages/mobile-runtime/src/onboarding-screens.tsx and business-screens.tsx
- uvse-web/apps/studio/sanity/schemaTypes/legalDocument.ts and userConsent.ts
- Current owner repo AGENTS.md, OpenAPI/test manifests and data-retention policy

## Required implementation order

1. Determine current, legal-reviewed Sanity document authority, dataset, publish privileges and exact kind/version/effective date. Refuse drafts, future-effective documents and wrong datasets.
2. Canonically export Portable Text to readable legal UTF-8 content with change detection. Preserve Sanity's SHA-256-of-Portable-Text and FastAPI's SHA-256-of-published-UTF-8 **separately**, with review/actor provenance. API owns immutable current publication and consent; do not store user consent in Sanity as a second writer.
3. Complete two unchecked, independent Privacy/Terms acceptance choices in both mobile apps; fetch from FastAPI and submit exact document IDs, versions and hashes. Support offline failure/retry, stale publication, changed effective documents, resume, decline and no business activation without current consent. Recompute at summary and activation.
4. Complete invited recipient/audience binding, required profile, optional KYC, real TOTP/recovery/PIN, exact state-version summary, atomic one-time confirmation, account activation, lost-response recovery and login.
5. Design a **separate avatar media capability** (not KYC) with verified own-subject binding, per-user revision, private encrypted/ACL storage, MIME/decode/size/pixel checks, EXIF removal, short-lived authorized retrieval, replace/delete and audit. Avatar is **optional** during account creation.
6. Implement gallery/camera request on demand, crop/preview, placeholder initials, progress/retry, change/remove in both onboarding Profile and Profile Settings; clear cached image on user switch/log out.
7. Regenerate OpenAPI clients, add negative/concurrency tests and perform both Client/Admin physical-device acceptance using synthetic records. Do not claim success from an opened form or canceled sheet.

## Threats and forbidden shortcuts

- Never ship Sanity write or privileged legal-publish keys in Expo. Never publish draft legal text automatically; verify legal approval and effective time.
- Never equate a Portable Text JSON hash with the SHA-256 of a UTF-8 text export. Never accept a stale legal version because it matches local mobile cache.
- Never place member images in public Sanity asset storage, reuse KYC assets for avatars, accept body user IDs, expose raw signed URLs in logs, or include private document/media in a summary.
- Never require an avatar to activate an account. KYC remains optional under current API policy.
- Do not use production credentials, upload real personal images, apply unapproved migrations or activate real member accounts merely to test the UI.

## Exit evidence

Record exact Sanity version/approval/source digest + FastAPI publication digest, actor/reason/effective time, API/migration/mobile SHA, consent evidence and audit, two mobile audiences, complete onboarding final state, photo upload/replace/remove, wrong-user/expired-session/size/EXIF cases, physical-device build metadata and remaining release blockers. Production remains NO-GO pending wider approvals.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
