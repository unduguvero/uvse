# Production gates and rollback

**Production NO-GO.** This run authorizes only development and isolated synthetic staging. Exact release identity, legal/compliance, independent security, Finance Operations and release-owner decisions remain required.

| Gate | Owner | Required evidence |
| --- | --- | --- |
| Consent, private avatar and optional KYC | Legal/Privacy, API, Mobile, Sanity operator | Exact approved text provenance and independent evidence of scope, custody, retention, publication and revocation. |
| Role, scope, payments and Grow | Product, Finance Operations, API and Mobile | Success and denial for each in-scope actor, independently approved test outcomes, exact ledgers, provider controls and completed non-loan journeys. |
| Daraja and Resend | Treasury, Finance Operations, communications operator | Explicit approval for provider sandbox credentials, callback reconciliation, sender verification and suppression. Any production rails remain separately gated. |
| Restore, workers and incident operations | Operations and Security | Current production backup restoration, tested rollback, worker/error alert routing, durable lease and retry outcomes, named on-call/support coverage and incident receipts. |
| Android and distribution | Release Engineering and owner | Production-signed Client and Admin, exact full SHAs and artifact digests, no-wipe A16 role acceptance, rollout and rollback plans. |
| Final decision | Release owner and independent reviewer | Distinct people, shared immutable release ID, source/artifact/deployment binding for all owners and release approvals dated on or before the ledger date. |

## Staging recovery sequence

1. Record the existing deployment, runtime settings by safe key name, target binding, current DB revision, worker state, timestamp and a fresh verified staging backup artifact. Confirm staging has synthetic data and establish a low-impact rollout window.
2. Build a candidate archive from the reviewed Git tree, verify its digest, and record the upload and deployment receipt. Probe actual HTTPS, validate authorized synthetic state and health dependency failure on an isolated clone, and compare durable worker effects with expected rows.
3. Freeze further synthetic mutations if readiness, custody, reconciliation or worker checks fail. Capture a post-failure backup and compare durable state. The old image is pinned to schema 0187. The 0188 migration refuses to discard recorded welfare evidence. A code-only rollback to the old image is unsafe after the schema changes.
4. Prefer a rehearsed forward-compatible recovery image at 0188 which preserves newly written records. Use the known-good baseline deployment and a checked restore point only under an approved data recovery procedure with admitted loss, DB compatibility and stakeholder impact reviewed. Verify readiness, migrations and ledger totals before resuming.
5. Any production rollback needs its own exact artifact, authorized environment, independently restored backup and owner approval. See [backup and migration evidence](03-HCODE-SERVICES-AND-DATABASES.md).
