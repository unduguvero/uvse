# KYC National ID and KRA Onboarding Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Complete optional Client/Admin KYC onboarding with encrypted identity numbers, private image/PDF evidence, and scoped manual review through FastAPI and Sanity Studio.

**Architecture:** PostgreSQL and FastAPI remain authoritative for KYC state, encrypted identifiers, private documents, authorization, audit and reviewer decisions. The mobile apps share an API-backed onboarding flow; the Sanity Studio reviewer tool authenticates the reviewer with FastAPI Admin login plus TOTP and proxies allowlisted requests through same-origin server routes. Sensitive files never enter Sanity schemas, dataset assets, CDN URLs, browser persistence or logs.

**Tech Stack:** FastAPI, SQLAlchemy/Alembic, PostgreSQL, Expo/React Native, generated OpenAPI TypeScript contracts, Next.js Route Handlers, Sanity Studio custom tools, encrypted private storage and ClamAV scanning.

**Spec:** `docs/readiness/kyc-national-id-passport-upload-2026-11-20.md`, `docs/readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md`, and the user's clarification that KRA PIN is optional, requires a certificate when supplied, and is reviewed manually in the official KRA PIN Checker.

## Global Constraints

- KYC remains skippable during activation onboarding.
- National ID submissions require a National ID number; passport submissions require a passport number.
- KRA PIN and its certificate are optional as a pair: neither is accepted; either one alone is rejected; both together require manual reviewer attestation.
- The API performs no KRA registry lookup; the reviewer manually checks the official KRA PIN Checker.
- KYC numbers and documents are encrypted at rest, owner/reviewer scoped, audited, and never stored as ordinary Sanity assets.
- Use a dedicated disposable PostgreSQL database for migration and persistence tests; never use the reusable E2E database or production data.
- Preserve existing wallet identifier, legal publication and avatar changes in their respective worktrees.

## Review Focus

- A partial KRA pair, malformed PIN, or absent optional pair must produce the documented outcome without blocking identity-only KYC.
- Replacing/removing a document must invalidate stale revisions and leave no active superseded ciphertext.
- PDF page/type/size validation and scanner outages must fail closed without persisting bytes.
- Reviewer details and document downloads must deny wrong role, audience, organization and revoked sessions, and must not be cacheable.
- Sanity proxy paths, methods, headers and origin must be allowlisted; tokens and PII must not enter local storage, Content Lake, analytics or logs.

---

### Task 1: FastAPI KYC identifiers, document sets and manual KRA review

**Files:** migration, compliance KYC contracts/models/service, KYC journey routes, body limits, private storage and ownership manifest; tests in `tests/test_kyc.py`, `tests/test_kyc_document_security.py`, and `tests/test_signup_http.py`.

**Interfaces:** owner upload/remove/submit routes accept versioned private image/PDF assets and typed identity numbers; reviewer routes return sensitive details only after current `kyc.review` authorization. KRA review requires `manual_check_completed: true` and records `verification_source="kra_pin_checker"`.

- [x] Verify fresh and populated disposable PostgreSQL migrations; regression-test `0047` legacy backfill while preserving the immutable legal-document trigger.
- [x] Add/adjust tests for National ID number and passport number required/encrypted, KRA pair optionality and pair mismatch, manual-review attestation, owner/reviewer denial, replacement/removal, PDF page limits and scanner outage.
- [x] Run the full API suite against guarded disposable PostgreSQL; `955 passed, zero skipped` with `UVSE_TEST_DATABASE_URL` pointing at `127.0.0.1:55436/uvse_foundation_test`, using `uv run pytest -q -n 0`; includes Alembic metadata drift and upload-cap concurrency regression.
- [x] Run `uv lock --check`, Ruff check/format, mypy, Pyright, architecture and `git diff --check`.

### Task 2: Mobile Client/Admin KYC submission and reviewer contracts

**Files:** `packages/api/src/onboarding.ts`, `packages/api/src/client.ts`, `packages/mobile-runtime/src/private-document.ts`, `packages/mobile-runtime/src/kyc-setup.tsx`, `packages/mobile-runtime/src/session.tsx`, `packages/mobile-runtime/src/business-screens.tsx`, OpenAPI and generated contracts, focused mobile tests.

**Interfaces:** both audiences use one shared KYC form with image camera/gallery and PDF selection, draft upload, explicit submit/remove, required identity number, optional paired KRA fields, progress/errors and revisions. The authorized reviewer UI is the Admin Sanity Studio tool backed by the FastAPI reviewer API, including the required KRA manual-check attestation.

**Runtime contract boundary:** Zod schemas validate owner, reviewer and pending-queue responses at the API client boundary. Keep the schemas aligned with generated OpenAPI TypeScript unions, reject malformed responses with a generic safe client error, and never include Zod issue details or identity values in surfaced errors.

- [x] Add failing mobile contract and flow tests for optional KRA, paired validation, PDF/document sets, explicit submit, removal, stale revision errors and malformed KYC API responses.
- [x] Regenerate OpenAPI TypeScript contracts from the FastAPI source.
- [x] Implement camera/gallery/PDF pickers with file-size, MIME/signature and owned-cache cleanup checks; keep factor-recovery image picker behavior unchanged.
- [x] Implement shared Client/Admin KYC UI and authorized reviewer UI; render PDFs only in an authenticated, non-persistent preview path.
- [x] Add strict Zod runtime schemas aligned to generated contracts and parse KYC API responses without exposing validation details.
- [x] Run focused and full mobile tests, type checks, lint and contract drift checks. Full suite: `pnpm test` passed all 12 Turbo tasks, including 22 boundary, 76 API, 71 runtime, 124 Client, 113 Admin, 64 auth and 4 contract tests.
- [x] Extend runtime Zod validation and malformed-response tests beyond KYC to authentication/onboarding, profiles and finance; retain the dedicated broader runtime-contract milestone as complete.

### Task 3: Secure Sanity Studio reviewer tool

**Files:** `apps/studio/sanity.config.ts`, new Sanity tool components, Next.js same-origin KYC proxy route handlers, and focused Studio/API proxy tests.

**Interfaces:** reviewer signs in with FastAPI Admin email/password, completes TOTP, selects an API context carrying `kyc.review`, and receives only an in-memory API session. The proxy accepts a fixed allowlist of authentication, context, queue, review, and private-document routes; all upstream base URLs are server configuration.

- [x] Add tests for origin/method/path/UUID/query allowlists, safe headers, no-store responses, upstream errors and binary content types.
- [x] Implement the auth/context/queue/detail/document/KRA manual-review tool using the FastAPI API as the only authorization source.
- [x] Ensure signout/unmount clears in-memory tokens and revokes the API session; do not persist tokens or KYC content.
- [x] Confirm no KYC schema, dataset asset, public URL or CDN reference is added.
- [x] Run Studio lint, tests and build. Focused proxy tests (7/7), TypeScript, lint and build passed.

### Task 4: Documentation, cross-repo verification and evidence

**Files:** KYC readiness specs, production execution plan, feature matrix, production audit and this implementation plan.

- [x] Correct the KRA rule to optional paired PIN/certificate and manual official-checker review.
- [x] Record implemented-in-progress state and exact remaining acceptance gates without marking production readiness complete.
- [x] Run required API, Mobile and Web Studio checks; record current limited device evidence and the unchanged shared E2E seed-state limitation accurately.
- [x] Capture current Samsung SM-A165F Client/Admin Welcome, sign-in form, and invitation Step 1 screens. These are debug-client UI captures only: no sign-in credentials, invitation continuation, KYC submission, KYC review decision, or financial action was performed in this pass.
- [x] Run documentation checks: all changed/new Markdown relative links resolve, `docs/FILE_MANIFEST.json` parses, and `git diff --check` passes.
- [ ] Complete the read-only cross-repo review before committing.

---

## Self-Review

- Coverage: covers national ID/passport numbers, encrypted persistence, image/PDF upload, optional KRA pair, manual review, both mobile audiences, Sanity reviewer access, migration checks, docs and release evidence.
- Step clarity: each task has a bounded file surface, producer/consumer interface, and focused validation commands.
- Type consistency: KRA review carries `manual_check_completed: true`; the API remains the source of reviewer capabilities and KYC revision.
- Review focus: all five listed risk classes have tests assigned to their owning API/mobile/Studio task.
- Proportion: the plan records interfaces and verifiable outcomes without reproducing implementation code.
