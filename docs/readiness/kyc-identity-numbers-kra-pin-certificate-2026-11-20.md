# UVSE Mobile KYC — National ID number, KRA PIN and certificate

**Requirement amendment:** 20 November 2026. Applies to both Client and Admin mobile onboarding and subsequent private KYC review/correction. **Mandatory feature for mobile launch**, but onboarding account activation must continue to follow the approved KYC policy (currently KYC is skippable). **Status: source gap; not yet implemented or tested.**

Read this **with** [National ID and passport image/PDF upload matrix](kyc-national-id-passport-upload-2026-11-20.md), [full onboarding/consent/avatar specification](mobile-onboarding-consent-avatar-2026-11-20.md) and [binding mobile launch scope](mobile-only-launch-scope-2026-11-20.md).

## KYC form and conditional evidence

### National ID route — Kenyan national ID

1. Show a **National ID number** input (required for a submitted National ID case), collected before document upload. Retain leading zeroes and treat as an **identifier string**, not a numeric quantity. Strip surrounding whitespace; constrain allowed characters by a reviewed national-ID policy without assuming a universal fixed length. Never automatically infer national ID from the user profile.
2. Document mode choices:
   - **Two images**: independent **Front** and **Back** JPEG/PNG, each from camera or gallery, visibly labeled.
   - **One PDF**: includes the **front and back** scans.
   - **Two PDFs**: separately label **Front PDF** and **Back PDF**.
3. Do not accept a submitted national-ID verification case with the number but missing side(s), or with the image/PDF evidence but an empty number. Reviewer should check the typed ID number against the uploaded front and back, including image clarity and validity.
4. If the user changes the national ID number or evidence, mark the relevant verification state `needs_review`/existing pending state, increment revision and invalidate prior approvals as policy requires. Do not change account IAM identity or wallet ownership based on an unverified uploaded number.

### KRA PIN certificate — Kenyan individual

1. Show a separate **KRA PIN** text input and **KRA PIN certificate** upload. For a Kenyan individual submitting a **National ID KYC package**, require **both** the KRA PIN field and the matching certificate unless a specific approved exemption exists. Keep the applicability/exemption policy server-owned; do not implicitly impose Kenyan KRA requirements on every foreign passport holder or change the existing onboarding KYC-skip decision.
2. Accept exactly **one** certificate: **PDF** chosen from files or **JPEG/PNG image** taken by camera or chosen from gallery. Show preview, replace/delete, progress, retry and explicit upload confirmation. PDF is the typical downloaded KRA certificate; allow image scans with equal content checks.
3. Individual KRA PIN format (from official KRA): **11 characters**, `A` + **nine digits** + **one letter**, e.g. `A123456789Z`. Normalize by trim + uppercase; validate with `^A[0-9]{9}[A-Z]$` for **individuals**. KRA states company PINs begin `P`; do not silently accept a company PIN as an individual's PIN. If a business/corporate KYC path is separately approved, support `^P[0-9]{9}[A-Z]$` in that **distinct** subject type. Official reference: https://www.kra.go.ke/component/kra_services/service/16
4. Validate the entered PIN against the visible PIN on the certificate during reviewer acceptance. An 11-character regex match or successful upload is **not KRA registration verification**. Do not promise automated KRA registry validation without an authorized provider/API and approved integration. Allow reviewer `verified`, `needs_changes`, `rejected` with bounded reasons and authorized audit.
5. The KRA PIN number and certificate must be stored as sensitive verification data, not public profile fields, wallet lookup identifiers, login options or standard notifications. Expose only masked/necessary fields in Mobile summary and reviewer listings.

### Passport alternative

- For a passport KYC case, show a **Passport number** field, plus **one image or PDF** of the identity page as previously agreed. Restrict formatting according to actual jurisdiction/document policy rather than assume Kenyan national ID format.
- A user without a Kenyan national ID should not be forced to invent a national ID number. KRA PIN requirements for passport holders must be decided by approved residency/tax/onboarding policy. If KRA PIN is required for a particular eligible passport holder, require both PIN + certificate; otherwise show `not_applicable` or equivalent audited status, not a fake value.
- Do not silently change existing optional KYC into mandatory account activation. Financial eligibility may impose stronger KYC completion separately, subject to explicit approved policy.

## Data and API design — extend existing KYC, do not duplicate

The 20 November inspected `uvse-api` main has `national_id_front`, `national_id_back`, and `passport` KYC asset kinds, encrypted JPEG/PNG uploads, owner/scoped reviewer authorization, case revisions and review states; it has **no KRA certificate asset kind, KRA PIN field or PDF support** in that KYC path. Update:

- Versioned KYC form contracts to represent `national_id_number`, `passport_number`, `kra_pin`, chosen document route, certificate attachment, upload count and current completeness/review state. Keep distinct `KycCase` and asset semantics; avoid client-controlled `user_id`, organization/tenant or reviewer decisions.
- PostgreSQL/Alembic migration for sensitive numbers and certificate asset metadata, encrypted values (at rest), server-side keyed lookup/hash where uniqueness or duplicate detection is expressly approved, per-user revision and audit without leaking full values. Do not put raw PIN/ID in ordinary full-text search, logs, mobile analytics or email. Decide uniqueness/collision and existing KYC backfill policy before imposing unique constraints; don't break historical cases.
- Server-side **atomic document-set submission**: typed numbers + required file set are validated for the selected KYC route before transitioning to submitted/reviewable. Store drafts separately from final submissions; partial or failed uploads cannot become `verified`. Ensure idempotent retries, replacement and concurrency protection.
- Decode/re-encode and remove EXIF/GPS from JPEG/PNG; securely validate/scan/sanitize PDFs, limit size/page count and embedded scripts/attachments/password locks, then present only safe reviewer content. Preserve compliant originals where evidence retention policy requires it.
- Owner-authenticated upload/download/replace/delete and authorized organization-scoped review. Reviewer may compare typed number with certificate/ID side without exposing content to unrelated roles. Audit who accessed sensitive documents, decisions and changes.
- Support state refresh in both mobile apps and document correction after `needs_changes`. Backend is the single authoritative source of verification statuses; any Studio projections remain subordinate.

## Sanity and storage security

The user wants KYC documents **available for authorized review in Sanity**. **Never upload National ID scans, passport scans or KRA PIN certificates to ordinary Sanity dataset image/file assets.** Sanity's official docs confirm those assets are retrievable via the public CDN even for private datasets: https://www.sanity.io/docs/content-lake/manage-assets

Use **one** reviewed private route:

- **Verified private Sanity Media Library**: confirm private visibility is set **before** upload, availability/entitlement, signed URL expiry, reviewer role checks, source-of-truth references, deletion/synchronization and audit. https://www.sanity.io/docs/media-library/asset-visibility
- **Preferred safe fallback:** existing FastAPI encrypted private KYC storage with an access-controlled Sanity Studio reviewer integration that fetches authorized bytes through a short-lived FastAPI endpoint/proxy; do not expose a permanent URL or copy raw media to normal Sanity assets.

In either route, PostgreSQL remains authoritative for owner identity, KRA PIN and ID number, KYC review outcomes, tenant scope and audit. Do not put full sensitive numbers in ordinary Sanity documents, web asset references, client-side logs or Git.

## Mobile form UX and validation

- **National ID**: first field for number; then image/PDF upload mode, per-side labels, previews, progress and correction.
- **KRA PIN**: PIN text field with uppercase normalization and inline format errors, then **KRA PIN certificate** image/PDF uploader. For a submitted Kenyan National ID KYC package, both are required unless server policy explicitly exempts that case; uploads may remain drafts, but a required PIN section is not complete until number **and** document exist.
- **Passport**: number + one identity-page image/PDF; separate conditional KRA section only if policy says it applies.
- Show consent/privacy notice for government IDs, document-purpose, reviewer, retention and controls before upload.
- Provide step indicators, validation errors, skip/resume under approved existing optional KYC policy, `pending_verification`, `needs_changes`, `verified` and `rejected`; no false success.
- Field labels, screen reader and keypad configuration, paste support, accessible errors and camera/gallery/file permissions on demand. Do not copy sensitive numbers to clipboard automatically.

## Acceptance tests — mandatory

1. National ID number + two photos, one two-sided PDF, two side-labeled PDFs; missing/invalid ID, missing back, wrong media/type, network interruptions.
2. KRA PIN letter/digit format normalization, invalid length/prefix, one image or PDF certificate, missing PIN, missing certificate, mismatch typed PIN vs scanned certificate, replacement and resubmission.
3. Passport number + one image/PDF, KRA required vs not applicable policies for actual identity subject; no invented national ID requirement.
4. Concurrent uploads/reviews, stale revisions, atomic set submission, duplicate/replay, malformed/huge PDF/image, EXIF/metadata, retention and cleanup.
5. Role/tenant/owner privacy: no other user's PIN or ID, unauthorized reviewer, revoked session, signed URL expiration, private Sanity Media Library vs backend-proxy denial, redacted logs/audit.
6. Complete Client/Admin role journeys on an actual Android device with synthetic fixtures, guarded PostgreSQL state, review decisions, error messages and correct status after restart.

**Acceptance:** KYC completeness and verification are proven independently of the typed identifier's regex; account activation and financial access follow separately approved KYC policy. Production remains **NO-GO** until all broader launch gates are accepted.
