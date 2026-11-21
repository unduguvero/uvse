# UVSE Mobile — full onboarding, Sanity legal consent, and profile avatars

> **New identity/KRA field amendment:** [National ID number and KRA PIN certificate](kyc-identity-numbers-kra-pin-certificate-2026-11-20.md). In the KYC step, collect the required ID/passport number before identity evidence. The KRA PIN and matching certificate are optional as a pair for either route: accept neither and reject either supplied alone; manually check both in the official KRA PIN Checker when provided. National ID, KRA certificate and profile avatar have separate privacy, media and review lifecycles.

> **KYC media amendment:** [Secure national ID and passport image/PDF uploads and Sanity Studio integration](kyc-national-id-passport-upload-2026-11-20.md). Images: separate ID front/back via camera/gallery. PDF: one document covering both sides or two side-labeled documents. Passport: one image/PDF. This is **separate from avatars**. The existing FastAPI image-only encrypted KYC implementation requires PDF capability; do not expose raw documents as ordinary Sanity dataset assets.

**Requirement approved for first mobile-only launch:** 20 November 2026  
**Applies to:** both **Client (Members and member executives)** and **Admin (authorized Foundation/Branch/CBO/Group staff)** Expo applications, with FastAPI-owned authority.  
**Status update (21 November 2026):** The current API/Mobile/Web feature branches contain the Sanity-to-FastAPI legal publication bridge, separate private profile avatars, and typed National ID/passport plus private image/PDF KYC with optional paired KRA review. The API suite passed 955 tests with zero skips on guarded disposable PostgreSQL and its required static checks passed; Mobile's 12 Turbo tasks, typecheck/lint/contract checks, and Studio's 7 proxy tests plus lint/typecheck/build passed. Current Samsung SM-A165F captures verify Welcome, sign-in forms and invitation Step 1 only; credentials were not submitted. Prior password/TOTP/workspace screenshots are historical evidence. The full physical invited-onboarding chain is **not accepted**: legal publishing/effective consent, profile/avatar update, KYC owner upload and reviewer decision, recovery/Wallet PIN, and final atomic activation still need device and persistence evidence. KYC remains optional. [Binding mobile-only scope](mobile-only-launch-scope-2026-11-20.md). **Production remains NO-GO.**

**Identity addition:** after the invited profile is completed, FastAPI assigns one globally unique username from the first and last name. It stays attached to the identity when the display name changes and is included in the final onboarding summary and Profile screen. Email already bound and verified by the invitation is not verified again. See the [identifier and recipient lookup foundation](identity-wallet-identifiers-recipient-lookup-2026-11-20.md).

## Inspected existing source (at 20 November GitHub main)

- [Sanity legalDocument](https://github.com/miannilisso/uvse-web/blob/main/apps/studio/sanity/schemaTypes/legalDocument.ts): `privacy` and `terms` Portable Text documents with kind, version, title, effectiveAt, body, `sha256:...` hash and `approvedForUse`. Legal seed imports **unapproved drafts with effective date 2099**, not launch-ready publications; publishing needs actual legal review.
- [Sanity userConsent](https://github.com/miannilisso/uvse-web/blob/main/apps/studio/sanity/schemaTypes/userConsent.ts): existing document schema with baseline/final stages and an optional/signed-certificate projection. **Do not create a second authoritative consent ledger** or leak member PII into a public content dataset merely because the Studio schema exists.
- [FastAPI compliance policy](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/domains/compliance/service.py): versioned PostgreSQL `uvse_legal_document`, `uvse_current_legal`, immutable `uvse_consent_evidence`, transaction-bound explicit acceptance and audit/outbox effects. [Publication CLI](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/domains/compliance/publish_file.py) accepts an operator-approved UTF-8 file and computes its own bare lowercase SHA-256.
- [Current legal API](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/api/journeys/router.py): `GET /api/v1/legal/current`, onboarding consent `POST /api/v1/onboarding/{audience}/consent`; consent references exact `document_id`, `document_type`, `version`, `content_hash` and `accepted`. Current API kinds are `privacy_policy` and `terms_of_service` (not the Sanity strings).
- [Current Mobile legal UX](https://github.com/miannilisso/uvse-mobile/blob/main/packages/mobile-runtime/src/onboarding-screens.tsx): separate checkboxes, versions, expandable full legal text, retry, acceptance payloads and onboarding gates already exist. Extend these; do not create a separate direct Sanity client in Expo.
- [Profiles and storage](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/domains/iam/profiles/contracts.py): FastAPI profile supports first/middle/last name, international phone and revision, **no avatar**. [Mobile profile editor](https://github.com/miannilisso/uvse-mobile/blob/main/packages/mobile-runtime/src/onboarding-screens.tsx) and Settings edit form exist. [Private image canonicalizer](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/integrations/private_storage/images.py) already strips metadata and validates JPEG/PNG in the KYC context, but avatars must remain a distinct profile-media ownership/retention capability.

## Mandatory full onboarding journeys (both audiences)

1. **Welcome / join or invited registration**: resolve exact invitation, audience, recipient, role and organization/workspace. No open self-registration. A recipient-bound invitation already verifies the invited email; never request a redundant second code unless real API policy changes.
2. **Credential setup, legal review and explicit consent**: secure password/session flow; retrieve effective, approved Terms and Privacy documents **through FastAPI**, show readable full text, title, version and effective date and require **two separate, initially unchecked** acceptances. No assumed consent, mandatory marketing opt-in, or skipped acceptance for either app.
3. **Profile details and optional avatar**: name, phone, visible immutable email and opt-in image selection. Use exact authenticated subject, validated revision and server-written profile/media state. **Avatar remains optional** and cannot be a hidden activation requirement.
4. **KYC**: support current API's optional skip, submission, private proof, review state, correction/retry and privacy notices. Do not change optional KYC into a mandatory onboarding blocker without a new approved policy.
5. **Security setup**: server-verified TOTP, one-time recovery-code acknowledgement, six-digit Wallet PIN, protection against reuse/replay, session-bound fresh proof and clear recovery routes. Do not display secret provision URI/recovery values after acknowledgement.
6. **Review/summary**: display exact account audience, assigned role and scope, safe profile/avatar preview, KYC status, server-calculated security gates and **each accepted legal title/version/document ID/timestamp**; use the server's `state_version`.
7. **Explicit final confirmation**: one intentional action; FastAPI compares current effective publications and gates atomically, persists confirmation/activation/audit/outbox and issues eligible scoped business session only after commit. Support network-lost-response recovery and resume without a second assignment.
8. **Success / correct home**: authorized Client home or selected Admin workspace; refreshing/reopening/deep-linking stays gated until complete. An incomplete or outdated-legal account must not receive business authority.

## Sanity as editorial source, PostgreSQL as legal authority

**Data flow:** legal counsel reviews Portable Text in Sanity Studio → approved immutable version in Sanity → trusted server-side exporter/converter → authorization/validation and **explicit operator publication** into FastAPI/PostgreSQL → Mobile `GET /legal/current` → exact checked consent → immutable PostgreSQL evidence and audit → resumed/completed onboarding.

### Required publisher / synchronization contract

- Maintain unique approved `(kind,version)`, published content immutability, documented `effectiveAt`, authorized reviewer identity and reason, and approval audit. A Sanity draft, seeded 2099 publication, or `approvedForUse=false` **must never become current legal evidence**.
- Map Sanity kinds `privacy` → API `privacy_policy`; `terms` → `terms_of_service`. Define one **deterministic Portable Text → readable, accessible UTF-8 publication** conversion; preserve legal ordering, links, headings and meaningful formatting. Confirm approved export is semantically equivalent to the reviewed source.
- **Hashes are currently non-equivalent by construction:** Sanity hashes canonical JSON Portable Text with `sha256:` prefix; FastAPI hashes published UTF-8 file content, lowercase hex only. Store/verify **both** origin Portable Text digest and exact FastAPI published-content digest with mapping/provenance. Never strip prefix and pretend the digests match or bypass an API hash check.
- Choose an authenticated **pull or signed/replay-protected Sanity webhook triggering a review queue**, not unauthenticated public publication. Validate source dataset, schema, approval state, published/non-draft ID, effective time, immutable `(kind,version)` and content, size, idempotency and reviewer authorization. Do not automatically publish an unreviewed content edit.
- Reuse [FastAPI trusted legal publication](https://github.com/miannilisso/uvse-api/blob/main/src/uvse_api/domains/compliance/publish_file.py) and transaction/policy locks; add a safe controlled import/export adapter with dry-run, diff, reason code, audit, test fixtures and explicit authorized execution. Never embed Sanity write tokens in Expo or public Next.js bundles.
- **Fail closed** if either required effective publication is missing, invalid, unapproved, tampered, future-effective or unavailable. Show understandable retry/error UX; never silently fall back to legal text cached without current validation.
- Historical accepted evidence stays immutable when a newer version is published; **new onboarding** requires current version and rechecks during final confirmation. For **existing activated users**, define and approve a separate re-consent/continuing-access policy for material changes, then enforce it consistently in both mobile audiences without inventing silent grants.
- PostgreSQL is the authoritative user/consent and audit ledger. Sanity's userConsent/userProfile schemas may be deprecated, restricted or reconciled as tightly controlled **non-authoritative projections** only after a privacy/security review. Do **not** create new user-level consent certificates or duplicate sensitive records in Sanity by default.
- Required publication tests: draft/unapproved, 2099 future-effective, wrong dataset/kind, hash mismatch, changed Portable Text, duplicate version, concurrent publication, stale acceptance, user declines, network loss, audit/provenance and re-consent policy.

## Avatar upload — own profile, not KYC evidence

### API and storage

- Add an **own-avatar** resource accessible under authenticated restricted onboarding purpose and active business session for **both** Client/Admin audiences. Prefer one shared domain service and consistent `GET/PUT(or POST)/DELETE` or versioned operation contracts; regenerate OpenAPI → mobile generated contracts.
- Subject identity **must come from the verified bearer**; never trust a body `user_id` or organization ID. Allow only the owner (plus explicitly scoped, separately approved support procedures), independent of Group/CBO visibility.
- Private backend-controlled storage (encrypted-at-rest DB/object storage with ACL, short-lived authorized streaming/signed URLs). **Do not upload member avatars to Sanity public asset storage** or reuse KYC asset URLs. Keep lifecycle, retention and delete semantics separate from encrypted KYC artifacts.
- Validate actual decoded JPEG/PNG input, upload body and pixel limits (reuse existing 4 MiB/16 MP bounds initially unless the security policy approves smaller profile limits), decoded dimensions/frames, MIME-content match, malicious image/bomb handling and re-encode to remove EXIF/GPS/metadata. Generate a bounded square display thumbnail and canonical source on the server; no SVG or public unauthenticated file IDs.
- Persist safe `avatar_version`, MIME/size/dimensions, owner, revision, content digest, created/updated time and audit. Atomic replace/delete, old-object cleanup, cache invalidation and concurrency protection. Return a minimal avatar descriptor/authorized render endpoint, **not** base64 in a profile/summary JSON response. Prevent other-tenant/other-user reads and enumeration.
- Image is **optional**: missing, denied permissions, upload errors or no camera do not block legal acceptance, profile core fields, security or account activation. Remove/replace after onboarding without changing identity email or scope.
- Test payload size/malicious EXIF, wrong user/audience/session, revoked/expired bearer, concurrent replace/delete, retry/idempotency, orphan cleanup, cache/URL expiry, no KYC cross-access and security/audit/log redaction.

### Mobile Client/Admin UX

- Use existing NativeKit avatar/card, buttons, picker controls and theme tokens. In **Profile step** and **Profile Settings** show current photo or initials fallback, **Choose from gallery**, **Take photo** if supported on device, **Change** and **Remove** with appropriate permissions only when selected.
- Use existing Expo image picker / camera integration when available; add minimal supported package only if actually missing. Request camera/gallery permission just in time, support denial and cancellation, handle rotate/crop/preview, uploading/progress, failure/retry and placeholder rendering. Avoid permissions at app launch.
- Display and refresh the server version after upload, remove, app restart and account/workspace switch; never show another user's cached avatar after logout or switching identities.
- Accessibility: descriptive avatar labels, clear button names and errors, VoiceOver/TalkBack and reasonable touch targets. Do not expose the photo in push notification payloads, audit details or unredacted screenshots.
- Profile photo does not prove KYC, consent, identity verification or staff membership. It is a visible profile preference only.

## Acceptance matrix

| Gate | Acceptance evidence |
| --- | --- |
| Sanity editorial → FastAPI approved legal | Authorized approved current Privacy/Terms versions, deterministic export/digest provenance, correct effective time, immutable Postgres publication and audit |
| Mobile legal review and consent | Both Client/Admin load full current legal text, separate affirmative unchecked choices, exact content hash/version refs, decline/partial/offline/stale handling |
| Version changes and onboarding resume | Historical evidence retained, stale acceptance blocked, resume and final confirmation recalculate current gates, no unauthorized business session |
| Profile fields + avatar | Own-only CRUD, validated/metadata-stripped private image, preview/update/remove during onboarding and Settings, optional and nonblocking |
| KYC, MFA, recovery, Wallet PIN | Actual server gates and device flows with negative/replay/lockout tests; optional KYC remains informational under existing policy |
| Final summary → activation | Exact `state_version`, explicit confirmation, atomic placement/session/audit/outbox, lost-response recovery, wrong-scope denial |
| Native acceptance | Both Android Client/Admin latest signed, embedded release bundles; multi-persona device flows, errors and log-redaction review |
| Operational/legal signoffs | Approved live legal text/consent retention/access, secure Sanity API tokens and publishing workflow, avatar storage retention, backups and support procedure |

**Business rule:** even if these gates pass, production release remains **NO-GO** until the rest of the mobile-only security, provider, legal, backup, incident and operations gates pass.
