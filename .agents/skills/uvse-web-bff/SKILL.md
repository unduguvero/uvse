# UVSE Web Client/Admin BFF security and functional integration skill

Use when replacing uvse-web's current Next.js informational shells with domain operations.

1. Inspect FastAPI route/OpenAPI/role contracts; treat old Django runtime descriptions as historical and reconcile in reviewed docs. Do not call deprecated Django.
2. Implement separate Client and Admin audience sessions with secure server-held tokens, HttpOnly/Secure/SameSite cookies and CSRF controls; validate origin, refresh rotation, logout and expiration. No browser localStorage tokens or privileged service tokens sent to client.
3. Use public reviewed @uvse/surfacekit exports and token mapping; basic usable cards, tabs, forms, dialogs, toasts and tables suffice. React component UI does not enforce domain permission.
4. Every API read/action requires server-authoritative role, tenancy, state and revision checks; errors must display without leaking sensitive payloads.
5. Browser acceptance on guarded disposable Postgres: allowed and denied users, cross-tenant IDs, revoked sessions, CSRF, slow/duplicate submits, correct balances, mobile-safe navigation, SSR and keyboard a11y.
6. Maintain independent uvse-web lockfile/package versions and include Sanity privacy/consent publishing constraints. Never upload KYC/private files to public asset URLs.

Output: exact route, BFF endpoint, server state, actor policy, test evidence, CSS/SSR result and remaining host adoption gates.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
