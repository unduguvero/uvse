# UVSE production release gate skill

Use for readiness reports, CI, deployments, provider sandbox, signing, backup and go/no-go.

- Start from uvse/docs/readiness/mobile-only-launch-scope-2026-11-20.md, uvse-api/docs/implementation/uvse-production-go-no-go.md and uvse/docs/status/production-audit-2026-11-20.md. **Client and Admin mobile** plus FastAPI and operations are in scope; browser Admin/Client parity and a new Control Center are deferred.
- Separate **planned, source-implemented, locally tested, integration tested, device accepted, provider-sandbox accepted, operationally accepted and production released**.
- Required P0: legal/custody/privacy, roles/identity, financial ledger and callback settlement/reconciliation, worker/inbox/email, production network/TLS/secrets, independent DB backup+restore, incident/on-call support, security assessment, signed release builds and rollback.
- Capture source exact SHA, build artifact digest, environment, operator, approval, test result, timestamp and evidence ref; unknown is not pass.
- Never invoke real production migration, payout, role bootstrap, secret rotation, delete or announcement without explicit approval.
- If any mandatory gate lacks an approved owner/evidence, output NO-GO and the concrete missing proof. The agent cannot sign off its own independent review.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
