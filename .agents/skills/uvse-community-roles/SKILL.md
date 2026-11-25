# UVSE community and organization role-coverage skill

Use for Foundation, Branch, CBO, Group, staff, membership, invitations, executives, organizational creation or archival.

1. Inspect uvse-api actual route/service/policy/contract plus Mobile API clients and screens. Build allowed/rejected actor × tenant × operation × lifecycle matrix before editing.
2. Separate Client Member and Admin audiences. Chairperson, Secretary and Treasurer are **member executive appointments**, not implicit administrator grants.
3. Prefer existing Community API lifecycle endpoints and NativeKit forms/sheets; don't implement competing membership stores. Server must scope reads, organization creation, staff/role changes and approvals.
4. Test authorized actor, wrong role, wrong tenant, revoked session, stale revision, concurrent request, duplicate idempotency and immutable audit/inbox result.
5. For UI test validation/loading/error/success, accessible labels, return navigation and persistence after refresh. Never mask server rejection with fake local state.
6. Stage against guarded disposable PostgreSQL; never use real member data or production admin bootstrap.

Output: capability matrix, repo SHA, API route, DB models/migrations, UI path, positive/denied tests, audited side effects, remaining blockers.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
