# UVSE production release gate skill

Use for readiness reports, CI, deployments, provider sandbox, signing, backup and go/no-go.

- Start from uvse/docs/readiness/mobile-only-launch-scope-2026-11-20.md, uvse-api/docs/implementation/uvse-production-go-no-go.md and uvse/docs/status/production-audit-2026-11-20.md. **Client and Admin mobile** plus FastAPI and operations are in scope; browser Admin/Client parity and a new Control Center are deferred.
- Separate **planned, source-implemented, locally tested, integration tested, device accepted, provider-sandbox accepted, operationally accepted and production released**.
- Required P0: legal/custody/privacy, roles/identity, financial ledger and callback settlement/reconciliation, worker/inbox/email, production network/TLS/secrets, independent DB backup+restore, incident/on-call support, security assessment, signed release builds and rollback.
- Capture source exact SHA, build artifact digest, environment, operator, approval, test result, timestamp and evidence ref; unknown is not pass.
- Never invoke real production migration, payout, role bootstrap, secret rotation, delete or announcement without explicit approval.
- If any mandatory gate lacks an approved owner/evidence, output NO-GO and the concrete missing proof. The agent cannot sign off its own independent review.

## Structured readiness report

- Maintain `uvse/docs/status/readiness-evidence-2026-11-25.json` as the structured evidence ledger and render it with the parent workspace's `make readiness-report` command. The Python renderer validates evidence paths, status values and full repository SHAs; it supports text by default and `--format markdown` for a Markdown report.
- Track implementation and acceptance separately. Use `pending`, `blocked`, `deferred` and `unverified` explicitly; a source implementation or reported automated test does not imply device, provider, operational or production acceptance.
- Assign one or more owning repositories to every launch and deferred-work entry. Repository ownership tracks the code/docs backlog; it is not a named release-owner approval or independent review.
- Update the ledger only when dated, exact-SHA evidence changes, and never date evidence after the ledger's `as_of`. Include the test environment and skipped/unrun cases. Keep the workspace migration and read-only `uvse_e2e` inspection in its separate environment-baseline section; neither closes product gates.
- A successful `make readiness-report` only means the ledger validated and rendered. It cannot promote NO-GO. A GO requires every required gate implemented and production-released; each gate must cite a common release ID, SHA-256 artifact digest(s), and full source SHAs for every owning repository. Separate owner-approval and independent-review evidence must identify distinct people and bind to that same release ID; approval/review dates must not follow `as_of`.
- Markdown output paths must remain inside the UVSE repository so evidence links resolve relative to the report location. Markdown sent to stdout uses `docs/status/` as its link base.
- Keep National ID/passport evidence and the optional KRA PIN/certificate pair accurate, private, and reviewer-scoped. KYC remains optional during account activation; never call KRA programmatically or use ordinary Sanity dataset assets for identity files.
- Keep Web Admin/Client parity, Control Center, Starlight, MCP and SurfaceKit Web adoption explicitly deferred unless an actual essential launch dependency is demonstrated.

## Workspace execution baseline

- Current independent checkouts are under `/home/mianni/Projects/unduguvero`. Use `gh-unduguvero` for authenticated GitHub CLI calls and verify the `unduguvero` account; use the configured `github-unduguvero` SSH identity for Git remotes.
- Use Node.js 24.22.3 and pnpm 12.21.0 through `fnm exec --using=24.22.3 -- corepack pnpm ...`; keep the API on Python 3.13 with `uv`. Do not change global defaults.
- Never reset or reseed reusable `uvse_e2e`; database checks there are read-only, and mutation tests use only the guarded disposable target. Keep private `_local` data out of Git and output.
- Preserve mobile-only launch scope and NO-GO readiness until owner-approved evidence changes the decision.
