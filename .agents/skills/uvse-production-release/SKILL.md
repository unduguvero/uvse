# UVSE production release gate skill

Use for readiness reports, CI, deployments, provider sandbox, signing, backup and go/no-go.

- Start from uvse/docs/readiness/mobile-only-launch-scope-2026-11-20.md, uvse-api/docs/implementation/uvse-production-go-no-go.md and uvse/docs/status/production-audit-2026-11-20.md. **Client and Admin mobile** plus FastAPI and operations are in scope; browser Admin/Client parity and a new Control Center are deferred.
- Separate **planned, source-implemented, locally tested, integration tested, device accepted, provider-sandbox accepted, operationally accepted and production released**.
- Required P0: legal/custody/privacy, roles/identity, financial ledger and callback settlement/reconciliation, worker/inbox/email, production network/TLS/secrets, independent DB backup+restore, incident/on-call support, security assessment, signed release builds and rollback.
- Capture source exact SHA, build artifact digest, environment, operator, approval, test result, timestamp and evidence ref; unknown is not pass.
- Never invoke real production migration, payout, role bootstrap, secret rotation, delete or announcement without explicit approval.
- If any mandatory gate lacks an approved owner/evidence, output NO-GO and the concrete missing proof. The agent cannot sign off its own independent review.
