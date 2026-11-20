# UVSE Mobile KYC — national ID and passport image/PDF uploads, private Sanity integration

> **Extension:** [Add typed National ID number, passport number where applicable, and KRA PIN number + one KRA certificate PDF/image](kyc-identity-numbers-kra-pin-certificate-2026-11-20.md). Number and evidence must form one reviewable KYC submission. For individuals KRA PIN format is `^A[0-9]{9}[A-Z]$` (11 characters); backend review verifies certificate content, not regex alone. KRA files must use private storage, not Sanity dataset CDN.

**Requirement extension:** 20 November 2026. **Launch scope:** both Expo Client and Admin onboarding and subsequent profile/KYC correction or review. **Production status: NO-GO.** This is a product and security specification; implementation not yet accepted.

## Mandatory input matrix

| Document selection | Count | Source | Required content |
| --- | --- | --- | --- |
| National ID, images | Exactly **2** images | Front: camera or gallery; Back: camera or gallery, independently | Distinct front and back sides, correctly labeled |
| National ID, PDF | Exactly **1** PDF | Device file/document picker | Both front and back scans in the same PDF, typically separate pages; **reviewer verifies the actual sides**, not merely page count |
| National ID, PDFs | Exactly **2** PDFs | File picker | One front PDF and one back PDF, explicitly labeled, contents reviewed |
| Passport, image | Exactly **1** image | Camera or gallery | Passport identity/biodata page |
| Passport, PDF | Exactly **1** PDF | Device file picker | Passport identity/biodata page; additional pages not required |

Use the selected document type to show only valid upload paths. A national ID submission is complete only when **both sides are represented** in one of the specified combinations; a passport requires one accepted file. Avoid silently accepting an ID front alone or treating one arbitrary PDF page as proof of front/back coverage. Specify a policy for replacing the entire submission when switching from national ID to passport. Require no unnecessary additional documents.

## Frontend: Expo Client and Admin

- In onboarding KYC step present **National ID** and **Passport** selection, then image or PDF option.
- For national-ID image mode, separate **Front** and **Back** controls; each has **Take photo** and **Choose from gallery**, preview, rotate/crop if supported, replace and retry. Recheck front/back assignments at submission.
- For ID PDF mode, allow **one PDF containing both scanned sides** or **two side-labeled PDFs**. Use the platform document picker, display filename, page count if safely known and preview/thumbnails through a controlled viewer. User confirms coverage; reviewer independently verifies correctness.
- Passport accepts **one image or one PDF**; show passport identity page guidance and preview.
- Images/PDFs show per-file progress, interruption, cancel, remove, retry, validation errors and preserved **draft** form selection; no false successful submission.
- Only request camera/media permissions when action is selected. Handle permission denial with alternate gallery/file option. Responsive mobile layouts, TalkBack, voice labels, contrast and touch targets.
- Do not capture photos to public camera-roll or temporary storage indefinitely; use private/cache files and clean up after completed/failed upload. Never expose original media in logs, crash reports, push notifications or screenshots.

## Backend contract and authorization

- Inspect current `uvse-api/src/uvse_api/api/journeys/kyc.py`, `domains/compliance/kyc/contracts.py`, `domains/compliance/kyc/service.py`, `integrations/private_storage/images.py`, and SQLAlchemy models/migrations before changes. KYC currently models `national_id_front`, `national_id_back`, `passport`, private owner/reviewer scopes and encrypted images, but upload canonicalization is JPEG/PNG only; **PDF is not yet implemented**.
- Extend the existing KYC service/contract rather than build parallel KYC state; represent ID submissions as a validated complete **document set** with asset type, face designation, media type, page count for PDF (if verified), original count and review/revision state. A one-file ID PDF must legitimately cover both sides. Choose a clear model for `national_id_front`/`national_id_back` under one PDF and update migrations, audit and all clients accordingly.
- Authenticate the uploading user, enforce correct session audience/purpose, owner binding, current tenant and review privileges. Body-supplied user IDs or file URLs cannot authorize uploads. Review routes must enforce least-privilege organizational scope and redact nonessential fields.
- Validate file signature/decoded format (not file extension alone), MIME agreement, bounded upload sizes, image pixel/animation rules, PDF magic/container structure, page counts, encrypted/password-protected PDFs, embedded scripts/attachments, malformed/compressed bombs, fonts/content and harmful files. Reject unsupported content safely; normalize or sanitize PDFs and run appropriate malware scanning before reviewer access. Preserve inspectable original evidence only under a defined compliant retention policy; avoid irreversible edits that undermine document verification. Re-encode/canonicalize JPEG/PNG and strip EXIF/GPS.
- Use server-generated asset IDs and versioned, idempotent upload commits. Partial uploads must not become a submitted complete case. Handle replace/delete/expiry/abort/orphan cleanup, review resubmission, concurrency and checksum/deduplication without leaking cross-user records.
- A user may skip KYC only if current approved onboarding policy permits; don't silently convert optional KYC into a mandatory activation gate. The eventual financial eligibility policy can independently restrict wallet/provider actions pending KYC verification.
- Every upload, removal, submit, reviewer access and review decision must be audited **without recording document bytes or unredacted personal identifiers**. Implement correct retention, right-to-access/deletion policy and incident handling.

## Sanity integration — mandatory privacy boundary

The user wants KYC images and PDFs available **in Sanity as well**. **Never upload identity media as ordinary Sanity Content Lake dataset image/file assets.** [Sanity's asset documentation](https://www.sanity.io/docs/content-lake/manage-assets) states dataset assets are publicly fetchable by anyone with the CDN URL, even on a private dataset.

Implement one of two acceptable models, subject to security/legal approval:

**A. Sanity Media Library with private visibility (only if enabled and verified):**
- Verify account plan/capability, private visibility, direct API/client access, supported image + PDF formats, signed URL expiry/rotation, no public CDN fallback and permissions for specific reviewer roles. [Official visibility controls](https://www.sanity.io/docs/media-library/asset-visibility).
- Upload **through trusted FastAPI/backend only** with server-held least-privilege credentials, after validation and malware scanning. Keep authoritative KYC case/status/permissions/audit in PostgreSQL; Sanity contains only an ACL-controlled private asset/reference and necessary safe review metadata.
- Protect mobile/download and reviewer access with backend authorization and short-lived signed delivery or streaming; reject any public URL or client-held Sanity token. Audit each access and test post-revocation unauthorized access; define deletion/synchronization failure behavior.

**B. Existing FastAPI private encrypted storage + Sanity Studio KYC review metadata:**
- Keep the original encrypted files in backend-controlled private storage. Add a tightly scoped Studio review interface/reference that retrieves media through a **FastAPI authenticated streaming/proxy** after checking current reviewer policy; do not store or expose the raw files or permanent private links as ordinary Sanity assets.
- Sanity may track non-sensitive review status/IDs or embed a protected reviewer UI, but PostgreSQL remains authoritative. Verify Studio access roles and visibility boundaries before making this live.

**If neither private Media Library nor a secure review integration is available, preserve backend-only encrypted storage and record the raw-Sanity-upload request as blocked.** This security constraint must not be bypassed to satisfy the integration requirement. Do not claim the Sanity upload is complete until actual private viewer and denial tests pass.

### Data transfer safety

Do not upload real national IDs/passports during automated tests. Use synthetic image and PDF fixtures; no PII in public datasets, source control, code-review-graph, build logs or chat. Ensure encryption at rest and in transit, resource/tenant-based access control, file retention/deletion and backups, provider residency/contract terms and independent review before storing real government IDs.

## Required acceptance tests

- ID: front/back separate camera photos, mixed camera/gallery images, one two-side PDF, two labeled PDFs, missing side, duplicate side, wrong order and replacement.
- Passport: one camera/gallery photo, one PDF, wrong/multiple extra files, content mismatch and correction.
- Bad inputs: invalid MIME/signature, oversized/truncated image/PDF, decompression bomb, password-protected PDF, scripts/attachments, malicious files, no content, network interruption, resumable progress, duplicate submission.
- Auth: wrong subject, wrong role/tenant, revoked session, old/stale case revision, signed URL expiry, private object unavailability, unauthorized reviewer, read-after-remove denial and audit correctness.
- Sanity: standard CDN upload is forbidden, private visibility + signed URL tested **or** backend-only media with secured Studio reviewer access; no long-lived browser secrets or public KYC URLs.
- Device: both Client/Admin (as permitted by role) can submit and review expected synthetic KYC cases with accurate progress, preview, resume, re-upload and reviewer feedback. Signed release-device evidence required for launch.

**Owners:** `uvse-api` KYC/storage/contracts, `uvse-mobile` onboarding and review UI, `uvse-web` **only** narrowed Sanity Studio secure review integration, `uvse` coordination/docs. Do not turn this into general web UI parity.
