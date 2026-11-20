# Undugu Vero parent-workspace agent contract — template

**Copy/merge into ~/Projects/undugu-vero/AGENTS.md only after inspecting the existing file.** These rules do not override repository-specific AGENTS.md.

## Active roots
uvse-api, uvse-design-tokens, uvse-mobile, uvse-nativekit, uvse-surfacekit and uvse-web are independent Git repositories. Optional uvse is the documentation/coordination repository; do not assume it is already cloned. Removed generic surfacekit and undugufcms are historical references only.

## Safety rules
- Preserve main, existing dirty work, secrets and ignored local evidence. Never reset/clean/force push or start a migration on an unapproved database.
- Ownership: uvse-api owns IAM, consent, finance, community, permissions, ledger, KYC, audit, notifications and approvals. uvse-mobile owns Expo workflows; uvse-web owns Next.js host/BFF; NativeKit is native UI; SurfaceKit is web DOM UI; design-tokens are neutral primitives.
- Never claim a UI card authorizes a domain action. Enforce identity, role, tenant, state, revision and idempotency server-side.
- Reject leaked secrets, raw KYC, wallet PINs, TOTP/recovery data or private screenshots in Git, MCP, chat or logs.
- No real provider payouts, production deploy, migration, secret rotation or customer emails without explicit operator approval. Use guarded disposable PostgreSQL; never reuse uvse_e2e for destructive pytest.
- Work feature-by-feature on separate branches, with negative tests, evidence and README/release status updates.
- Do not reintroduce old Django runtime, parallel business ledgers or obsolete UI-kit packages.
- Keep current host UI functional and accessible using NativeKit and SurfaceKit; cosmetic parity is not a product blocker.
- Never claim tests passed until executed for the reported exact SHA.

## Required discovery
Read each target repo's AGENTS.md, current contract docs, pinned toolchain, test scripts, OpenAPI and source route ownership. Detect installed code-review-graph commands and update graph only after validated source changes. Preserve Turborepo-managed agent blocks.

## Evidence and release
Every change report includes repo/branch/SHA, test commands, DB name/environment (no connection secrets), passed/failed counts, role-scope/negative checks, provider/worker/device status and blockers. Production remains NO-GO until independently approved safety, legal, operational and financial gates pass.
