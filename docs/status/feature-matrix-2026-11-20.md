# UVSE role × feature × evidence matrix — 20 November 2026

**Binding first-release scope:** [Client and Admin mobile-only launch](../readiness/mobile-only-launch-scope-2026-11-20.md). The **Web** column below is informational/deferred; "Not implemented" in Web is **not** a mobile-release failure. All listed **Mobile + FastAPI** operations remain subject to the approved supported-product/role launch scope and safety gates. Android release evidence is primary; iOS requires explicit inclusion/acceptance or approved exclusion.

**Interpretation:** "source exists" means a route/service/UI/API client was inspected; "local test reported" refers to source-owned dated test evidence; "end-to-end not verified" means the selected full action/persistence/provider/device effect has not been demonstrated here. Do not convert checkboxes to green without a specific actor, environment, request, DB/audit evidence and reviewer.

| Domain / operation | Actor and ownership | Backend | Mobile | Web (DEFERRED) | Mobile release gate |
| --- | --- | --- | --- | --- | --- |
| Invitation create/resend/revoke/accept, exact audience and recipient | Foundation/Branch/CBO/Group Admin per policy; Client invited Member | Source exists; new 20 Nov recipient verification | API-backed flows; device write journey not fully tested | Shell / not verified | Proof expiry/replay, wrong audience and recipient, all state/audit effects |
| Consent, private KYC, profile edit, onboarding completion | Invited Client / Admin | Onboarding/KYC API source exists | Screens and forms implemented; many device mutations not submitted | Not implemented | Exact legal tuples, encrypted private docs, revision race, final state |
| Login/TOTP/session, reset/recovery and Wallet PIN | Separate Client & Admin audiences | Real service/routes; new 20 Nov reset + migration 0045 | Segmented OTP and login/reset UI; partial device authentication evidence | No real BFF auth | Throttle/replay, MFA, cross-audience denial, revocation, leak tests |
| Org hierarchy, Branch/CBO/Group lifecycle | Foundation/Branch/CBO Admin scoped by API policy | Community routes and organization services exist; catalog still says planned | Community screens with some create/edit/archive controls | Not implemented | Full CRUD transition matrix, hierarchy movement, tests and audit |
| Membership, staff invites, role changes, executives | Branch/CBO/Group Admin and member executives; policy-controlled | Source exists for invitations, appointments and decisions | UI exists for many; device mutation/role coverage incomplete | Not implemented | Authorized+wrong-role cases, last-admin protection, revocation |
| Member community views/people/invitations | Client Member / enrolled Group | Read + respond APIs | API-backed views and invite actions | Not implemented | Privacy across organizations, pagination/search, read/accept/decline |
| Wallet summary/statement/reconciliation | Authorized member and scoped staff | Ledger/wallet/read/reconciliation code exists | Screens and API clients exist | Not implemented | DB consistency, pagination, wrong-tenant, hold projections |
| KES internal transfers, split/bulk and fee quotes | Member, executive, Branch Admin per policy | Quote/request/approval/ledger services exist | Client/Admin finance UI and clients; device writes not proven | Not implemented | 0 KES eligible internal fee, exact sums, quote expiry, concurrency/idempotency |
| Withdrawals/B2C and approvals | Authorized requester + true approver; independent source authority | Request/payout/callback/reversal paths exist | Request/decision paths; Admin /approvals route unavailable | Not implemented | Fee threshold policy, role separation, provider uncertain states/holds and settlement |
| STK deposit, callbacks and status query | Client Member; provider callback service | Deposit/callback paths exist | API client exists, first-step sheet tested and canceled | Not implemented | Real bounded sandbox correlation, duplicate callback, ledger credit once |
| Contribution join, assignment, partial payments/reminders | Member, Group/CBO Admin, scheduler | Contribution enrollment/scheduling/ledger code exists | Grow/Finance UI exists; device money writes unproven | Not implemented | Recipient eligibility, invoice/remaining, idempotency, queue and notification |
| Goal/escrow and MGR rotation/release/refund | Members, executive offices, Branch custodian, authorized Admin | Programs/MGR and release queues exist | Grow UI has proposals/participation and release actions | Not implemented | Approval quorum, segregated holds, exact participant order and full settlement |
| In-app notifications / email | All scoped audiences and provider | Inbox/read-all plus outbox/webhooks | Client/Admin notifications UI | Not implemented | Audit recipient coverage, Resend sandbox delivery/bounces, retries/alerts |
| KYC review and account linking | Authorized Admin and member | Source exists | Forms/source and selected read-only device sheets | Not implemented | Proof review, privacy, actor separation, audit and real staging mutation |
| Approvals and operational audit | Scoped Admin roles | Audit/approval APIs exist | Some in-screen actions; dedicated Admin approvals page unavailable | Not implemented | Queue action completion, cross-role rejection, durable audit and trace |
| Support/disputes/account deletion | Staffed Support and authorized data subjects | Support catalog planned; no verified active cases | Unavailable state for deletion and some routes | Not implemented | Implement supported safe path or approved staffed alternative; retention/legal approval |
| Analytics/report/export | Authorized role with scoped data | Catalog planned; some status/query endpoints | No full analytics parity demonstrated | Not implemented | Privacy-safe reporting, correct totals and filter scope |
| NativeKit / SurfaceKit UI primitives | NativeKit: mobile; SurfaceKit: browser | Domain-free | Alpha.8, source migration complete | UI library not adopted | Accessibility, token precedence, immutable artifacts and host tests |
| Production deployment, secrets, backup, observability | Operations and release owners | Config/runbooks exist, no production evidence | APK and debug QA only | No production hosting attested | P0 go/no-go, incident drill and signed artifact evidence |

## Role and permission requirements

- **Platform/Foundation Admin:** platform/foundation management and approved provisioning, not automatic permission to spend or approve members' money.
- **Branch Admin:** Branch scope and authorized subtree; certain Branch wallet internal transfers require fresh Admin TOTP and current server policy; keep exceptions explicit.
- **CBO Admin:** scoped CBO/Group membership, staff, contributions and approvals as allowed by API policy; do not equate UI visibility with authority.
- **Group Leader:** scoped Group administration and eligible source-side approvals only; no cross-organization command.
- **Member:** assigned Group/CBO reads, own wallet and participation, own-auth/consent; executive appointments are separate from staff identity.
- **Chairperson, Secretary, Treasurer:** equal member-level executive offices in approved product rules; may initiate proposals, but approvals depend on real amount/type/state rules and independently scoped approver.
- **Security and Support:** narrowly approved recovery/incident procedures, not a blanket finance backdoor.

Test every operation with permitted, wrong-role, wrong-tenant, revoked-session, replayed idempotency key and concurrent duplicate cases. Confirm journal and inbox/audit outcome for each money or role change. For missing APIs, implement only after checking generated OpenAPI and current domain services.
