# UVSE finance and authorization skill

Use for any changes to KES wallets, transfers, fee quotes, contribution, MGR, escrow, withdrawal, provider callbacks, approvals and audit.

- First read uvse-api domain policy, actual router/services, OpenAPI and finance operation runbook.
- Build actor/role/tenant/resource/approval/idempotency matrix; server policy always authoritative. Keep member executive appointments independent from staff roles.
- Enforce zero KES eligible internal transfer fees, configurable withdrawal policy, exact KES minor-unit balance and independent source approvals from **approved current policy**.
- Preserve append-only balanced ledger and holds, no direct UI balance edits, replay-safe provider correlation, one-time settlement and webhook source verification.
- For every command test valid actor, unauthorized/wrong tenant, revoked session, stale/duplicate/concurrent request, insufficient funds, cancelled state, uncertain callback and audit/inbox/outbox.
- Use guarded disposable PostgreSQL only. Do not use uvse_e2e for destructive pytest. External Daraja/Resend sandbox action requires explicit bounded operator approval.
- A UI action is complete only after durable server result and appropriate error/unknown handling; no mocked "success".

Report exact SHA, test DB target without credentials, journal invariants, role denial, audit and remaining provider/approval evidence.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
