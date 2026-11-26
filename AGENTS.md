# UVSE coordination repository agent rules

> **KYC data model requirement:** Read docs/readiness/kyc-identity-numbers-kra-pin-certificate-2026-11-20.md. Require a National ID number with National ID evidence, or passport number with passport evidence. KRA PIN and certificate are optional as a pair for either route: accept neither, require both when either is provided, and require an authorized reviewer to manually check the official KRA PIN Checker. Do not call KRA programmatically. Encrypt identifiers and files; restrict owner/reviewer access; do not display full numbers in analytics/logs or save KYC in public Sanity dataset assets. Do not silently turn optional KYC into a mandatory activation rule.

> **Mandatory KYC safety:** See docs/readiness/kyc-national-id-passport-upload-2026-11-20.md for national ID/passport camera/gallery/PDF upload matrix. Never upload raw ID/passport to ordinary Sanity dataset assets, regardless of private dataset; require actual private visibility or FastAPI encrypted storage + authorized Studio access, full negative tests and audit.

**Scope:** This repository is the independent UVSE engineering documentation/coordination hub. Do not mistake its docs for a running Control Center, Starlight site, MCP gateway or production system.

- Keep six active source repositories independent; `uvse` is the seventh product-workspace repository. `unduguvero-workspace` is the separate eighth management repository and canonical authority for parent configuration, orchestration, bootstrap and repository governance. Do not restore old generic surfacekit or deprecated Django repo to the active product workspace.
- For actual code changes, read the owning repo's AGENTS.md and current source. Preserve role/scope, data ownership and exact test evidence.
- **Launch-critical first feature:** full invited Client/Admin onboarding, current **Sanity-approved** Privacy/Terms publication into FastAPI, separate PostgreSQL consent evidence, optional private own-profile avatar in onboarding and Settings, TOTP/recovery/PIN and explicit final activation. See docs/readiness/mobile-onboarding-consent-avatar-2026-11-20.md. Do not use public Sanity for user avatars or duplicate authoritative consent.
- The **first production launch is MOBILE-ONLY**: Client and Admin Expo apps, FastAPI, database, providers, workers and security/operations. See docs/readiness/mobile-only-launch-scope-2026-11-20.md. Web feature parity, SurfaceKit host adoption, Control Center, Starlight and MCP are deferred; never mark them blocking unless an actual essential legal/backend dependency is demonstrated.
- Treat uvse-api's documented production decision as NO-GO until owner-approved new evidence exists. Never upgrade release status based on source presence, a synthetic wallet or a screenshot.
- On document changes, update status snapshot, feature matrix, roadmap and master implementation prompt consistently. Date the evidence, cite exact repo SHA and distinguish local tests from live provider/production acceptance.
- Maintain `docs/status/readiness-evidence-2026-11-25.json` as the structured readiness ledger and render it with `make readiness-report` from the parent workspace. Assign owning repositories to every gate; keep implementation and acceptance separate; preserve pending, blocked, deferred and unverified states; cite dated evidence and exact source SHAs. Repository ownership does not substitute for human release approval.
- Successful report generation is not production readiness. Migration checks, local/hosted test reports, debug APKs and screenshots do not close product gates. Keep read-only `uvse_e2e` evidence separate, Web parity deferred, and KYC optional during activation.
- For any future GO, require a shared release ID, SHA-256 artifact digest(s), and exact full SHAs for every gate's owner repositories; owner and independent-review records must name distinct people and bind to that same release ID. Evidence and approval dates must be no later than the ledger's `as_of`.
- Never commit credentials, full callback URLs, production ledger/KYC/member data, private images or secrets. Reference evidence through controlled locations and redact.
- Only modify external repos or parent workspace when the user explicitly authorizes work there; never silently clone, reset, merge, deploy or modify production.
- Parent `AGENTS.md`, Makefile, VS Code workspace, shareable workspace skills and restoration manifest are maintained only in the sibling `unduguvero-workspace` repository under `root-files/`. Inspect local files before synchronization; do not recreate canonical parent templates in UVSE. Workspace management does not own product documentation, production planning or readiness evidence.

Read docs/status/production-audit-2026-11-20.md and docs/UVSE_CODEX_PRODUCTION_MASTER_PROMPT_2026-11-20.md before starting new milestones.

## Local workspace execution

- This coordination hub is one of seven independent checkouts under the product workspace; source ownership remains in each owning repository. Shared local runtime storage is the ignored `_local` symlink.
- Use `gh-unduguvero` for authenticated GitHub CLI operations and verify the `unduguvero` account; Git remotes use SSH identity `github-unduguvero`. Never use bare `gh` for workspace operations.
- JavaScript repositories pin Node.js 24.22.3 and pnpm 12.21.0 unless their manifests document an exception. Use `fnm exec --using=24.22.3 -- corepack pnpm ...`; preserve global workstation defaults. The API uses Python 3.13 and `uv`.
- Never reset or reseed reusable `uvse_e2e`; inspect it only through read-only queries. Use the guarded disposable database for persistence tests. Keep credentials and `_local` runtime/evidence out of Git and command output.
- Run configuration, code, package, and automated verification before Android device E2E. Keep the launch mobile-only and production NO-GO until owner-approved release evidence supports a decision.
