# HCode services and databases

Observed 30 December 2026. HCode listed three running projects and TLS active for all three custom domains. Direct verified HTTPS probes returned HTTP 200 for API liveness and readiness and the site root.

| Environment | Canonical endpoint | Existing successful deployment | Services |
| --- | --- | --- | --- |
| Production | [API readiness](https://api.unduguvero.com/health/ready) | `289085f1-ed7c-4cf4-90f0-ef9452ff6ad4`, 14 December | Separate running PostgreSQL and Redis. Production remains NO-GO. |
| Staging | [API readiness](https://api.staging.unduguvero.com/health/ready) | `0bab67e0-94ef-4eb5-a829-66617f6e1c96`, 23 December | Separate running PostgreSQL, Dockerfile `presentation` stage and `/health/ready` target. |
| Marketing | [Live site](https://site.unduguvero.com/) | `ada7c4c8-cada-4db4-874c-9f0a65994a9f`, 18 December | Dockerfile-built site, no attached database. |

Direct hostname and certificate-chain verification negotiated TLS 1.3 on all three origins. The observed leaf expiries were 16 February 2027 for marketing, 16 March 2027 for staging and 18 March 2027 for production. The local certificate receipt records the full UTC expiration timestamps and digests.

HCode records these as manual uploads with null `commitSha` and no GitHub repository connection. The December 23 staging receipt associates the running baseline with API `4372386a57e8efb670002d4d7ebaffeb06754cdb`. The December 18 site receipt associates its upload with source `d68ccf1d469eae40fd511de58757029522abd4c4` and site tree `b66b4315bb202a0ac1d7f40a2470a3291f42a817`. Record any future candidate upload with the source ZIP digest, immutable Git SHA/tree, HCode source/deploy IDs, image digest when exposed, configuration receipt and test result.

Plan quota was 4 GiB RAM with 81% used, three running projects of five, and three database resources of three. HCode's project task API listed zero configured schedules on both APIs. The Presentation image owns its subprocess worker loop. Command invocation or process liveness alone does not establish durable job completion.

## Backup and migration

- Staging backup `dc413b61-999b-4447-9d01-d1db1036e239`, 30 December at 00:57 UTC, was downloaded and restored into isolated network-none PostgreSQL 16.15 with a private transient data directory. Transport SHA-256 `83259b232a902173a92053fe04df368542e4f20fe4565088a66973a003e52147`.
- The staged database binding marker, expected API-owned tables, schema revision `0187_exit_payout_failure`, balanced journals and wallet projection reconciliation checked out. Exact API `382743bd44074877b9b8cd62bbc9d3392606a251` upgraded the restored staging copy to `0188_welfare_proposal_evidence`, downgraded the empty new evidence table, then upgraded again and passed Alembic schema comparison. Journal and wallet checkpoints were stable through the round trip.
- A fresh preflight stage backup `bd074889-82f1-45ec-92d8-bf2011c7df2c` at 05:54 UTC was restored in isolation. Transport SHA-256 `dd460e61589bb358cab5e814048c3271ea3f7b93788b94c9b119538773979956`. Hosted read-only preflight returned the synthetic binding marker, schema 0187, 29 balanced posted journals, fully reconciled wallet projections and zero active business sessions created in the prior 20 minutes.
- The production PostgreSQL backup `3c4cea69-d58d-40af-962a-30d2b111a309` was ready at 00:55 UTC on 30 December. The latest production artifact was not restored during this milestone. Backup retention is seven days.
- The reusable local `uvse_e2e` database was verified only with `BEGIN READ ONLY` and `ROLLBACK`. PostgreSQL reported 17.11 and schema `0060_stk_callback_race_recovery`. This is workspace evidence.

## Candidate provenance

Lineage API source ZIP SHA-256 `7c9c40b577bd69850e1519395f7e4443394645e7f26b9d43e600b21651dd3694`. Its local OCI index digest is `sha256:6cdaface8c760f076592be870cca7cfa3ac3cf98d783e37f4e32d742de101559`. Both correspond to `382743bd44074877b9b8cd62bbc9d3392606a251`. The two baseline deployments in the table establish the production and staging starting points.

The focused API safeguards candidate `c4183ac0ed940b93cbaf4d48d9e92376b584f84d` passed the same isolated network-none staging backup restore and round trip. The local 0188-compatible recovery rehearsal switched from that candidate to `e9bbac42de824ff1b0f24e4eb9c9c66759079643`, returned both health routes successfully, and retained the synthetic post-migration witness without restoring a backup.

The candidate ZIP passed checksum verification and was uploaded as `8b71eb1d-653c-4764-9ea3-72737036d2b6`. The separately rehearsed, schema-compatible recovery archive was uploaded as `9cb24cca-2e26-4c05-9819-748edb195441`. The candidate was deployed from that verified ZIP under HCode deployment `23dee975-0790-4514-9281-0440e5789b6c`, completed 06:22:44 UTC. HCode detected the Dockerfile image CMD for the service on port 8000. HCode reports a manual deployment and null provider commit SHA. The upload receipt, verified archive hash, runtime revision metadata and live contract bind the deployment to the exact source.

A readiness probe returned HTTP 502 during rollout. Both custom-domain health endpoints subsequently returned HTTP 200, the project reported running with no crash loop, and the 486 live OpenAPI paths and schemas matched the candidate export. Staging PostgreSQL 16.16 reported `0188_welfare_proposal_evidence`, the synthetic binding marker, 29 balanced posted journals and reconciled wallet projections. Daraja sandbox/STK and Resend flags remained disabled.

Foundation, Branch, CBO, Group and Client Member synthetic roles verified Finance reads and wrong-audience denial. CBO and Group also verified own savings statements and wrong-organization denial. The previously approved synthetic savings request replayed to its original journal with identical statement and wallet. The five-minute post-rollout runtime tail contained 21 successful worker calls across 20 kinds, with zero termination or nonzero markers in the sampled window. Read-only worker snapshots showed zero due jobs, expired leases, dead-letter jobs or enabled durable schedules, and the posted-journal count stayed at 29 after the hosted checks. Monitored recurring jobs and durable worker side effects remain open. See the [feature matrix](05-FEATURE-ROLE-AND-FINANCE-MATRIX.md).
