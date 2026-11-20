# Identity and wallet identifiers, recipient lookup, and transfer selection

**Status:** implemented on the API and Mobile feature branches; automated acceptance and a limited Android UI smoke passed on 20 November 2026. Full API-backed Android acceptance and production enablement remain open. This requirement was added to the production goal on 20 November 2026 and was prioritized ahead of completing onboarding or wallet transfer UI. The work extends existing API/mobile progress and does not restart completed milestones. Screenshot parity remains deferred.

## Required identifiers

- Every provisioned wallet has a server-generated account number in the canonical `AB12-CD34-EF56-GH78` format. Generation uses a cryptographically secure random source; PostgreSQL enforces global uniqueness, format, non-null after a safe backfill, and immutability. Account numbers are identifiers, never authentication factors. Existing journal rows, wallet IDs, balances, holds, and provider references do not change.
- Each completed profile receives one server-generated, globally unique username based on the saved first and last names. Transliterate to lowercase ASCII, remove every character outside `[a-z0-9]`, then concatenate without separators. The allowed format is `^[a-z0-9]+$` (maximum 32 characters). If that base is taken, append a random lowercase alphanumeric suffix of 2–5 characters and retry atomically; when both names normalize to empty, use `member` as the base. A username stays with the identity when its display name changes. A database unique index is authoritative. Existing complete profiles are backfilled; incomplete pending onboarding subjects receive their username when the profile is first completed.
- Closed identities and closed wallets keep their identifiers reserved. A backfill must not recycle an identifier or reinterpret an existing record.

## Secure recipient resolution

- An authenticated business session may search an exact email, username, or wallet account number. Submit the search in a no-store request body; never put email or account numbers in URLs, logs, analytics, or error text.
- Resolve identifiers to server-side identity/wallet IDs. Return only active recipient wallets allowed by the actor's existing source-wallet, audience, role, and organization-scope policy. Client transfers remain same-CBO member transfers or currently allowed related organization transfers. Admin transfer lookup is restricted to a Branch Admin with the existing `finance.branch.transfer` capability and the selected Branch's subtree. Other Admin roles receive the existing denial.
- A name or identifier match never grants transfer permission. Do not reveal whether an ineligible or nonexistent target exists; return the same empty result. Apply bounded exact matching, rate limits, and `Cache-Control: no-store`.
- If the resolved person has multiple eligible wallets, return every eligible wallet with its wallet ID, account number, safe display name, owner/scope label, and currency. The user selects a specific wallet. A quote and final request revalidate the exact destination wallet, actor, scope, state, fee and approval policy; account number is never accepted as transfer authority.

## Integration sequence

1. Update the implementation plan and role/feature/evidence matrix.
2. Add the API migration, safe username/wallet backfills, constraints, unique indexes and immutable-field guards. Prove migration safety on a dedicated disposable PostgreSQL database, not the reusable E2E fixture.
3. Add FastAPI username/profile/summary and wallet account-number contracts, recipient lookup, scope denials and transfer destination revalidation. Preserve existing API behavior where it is still supported.
4. Add generated API contracts and mobile API-client lookup. Show username in completed onboarding/profile, account number in wallet/profile finance summary, and exact eligible wallet selection in Client and supported Admin transfer steppers.
5. Complete and verify the remaining onboarding and transfer stages against these identifiers. Do not send real funds or enable an unconfigured provider.

## Implementation and verification progress — 20 November 2026

- API: migration `0046_identity_wallet_identifiers` generates/backfills identifiers, enforces username uniqueness and wallet account-number uniqueness/format/immutability, and fails closed if an active identity lacks a profile needed for a safe username. Profile completion assigns a stable username; wallet provisioning assigns a cryptographically random account number. Onboarding/profile/wallet/quote/transfer contracts expose the required identifiers. `POST /api/v1/finance/recipients/lookup` performs exact, no-store, rate-limited resolution and applies current Client and Branch Admin scope rules.
- Mobile: generated OpenAPI contracts are current. Client and Branch Admin finance flows accept email, username or account number, show matching eligible wallets with account numbers, and retain specific-wallet selection through quote/review. Completed onboarding and Profile expose the username; wallet summary exposes the account number.
- Source commits: API `1ba477a6eb308cd8bf0ac14a13d3b6010d574edc` and Mobile `ebcc607adf94682c6630aeeea80fa4b76320f32a`; both feature branches are pushed.
- API acceptance: the full warning-strict PostgreSQL suite passed **893 tests, zero skipped** on a named, disposable local PostgreSQL container. `uv lock --check`, Ruff check/format, mypy, Pyright, architecture checks and `git diff --check` passed; the updated migration also passed `alembic upgrade head` and `alembic check` on a fresh named disposable database. The reusable seeded E2E database was not used or migrated.
- Mobile acceptance: the final full workspace run passed **124 Client, 113 Admin, 72 API-client, 67 runtime, 64 auth, 4 contract, and 22 NativeKit-boundary tests** (466 total); TypeScript typecheck, ESLint and generated-contract drift check passed. Focused finance journeys exercise Client exact-email lookup and Branch Admin account-number lookup.
- Limited Android UI smoke: debug APKs were installed on Samsung SM-A165F. The Client opened light welcome and login; the Admin opened dark login, invitation onboarding step 1 and the expanded pinned help accordion. APK SHA-256 values: Client `cd240869285611ea45071bf3491f2ccab92f01e3e5cf5dbfbdb633742ac4772b`, Admin `fdb83629ad4658496c31dd0e3f1a48ba91cdda07564f888d4e412eacddccad42`. An Admin screenshot is retained locally under `_local/evidence/screenshots/mobile/2026-11-20-wallet-identifiers-qa/`; it is not committed.
- Not accepted by this evidence: API-backed sign-in/MFA, a full on-device onboarding/activation, on-device recipient lookup or transfer, remaining onboarding/legal/avatar milestones, the full production role/security edge-case matrix, provider sandbox operations, and production release approval. No real money or provider action was submitted. Continue with these remaining milestones; do not repeat identifier implementation.

## Acceptance evidence

- Existing users/wallets backfill once, remain stable on repeated migration runs, and have no duplicate identifiers. A missing profile on an active account must be resolved explicitly; do not invent a name or silently assign an ambiguous fallback.
- Concurrent profile completion and wallet provisioning never produce duplicate identifiers, leak partial state, or lose the caller-owned transaction. Rename keeps username unchanged. Account-number updates after assignment fail at the database boundary.
- Lookup supports exact email, username (case-insensitive), and normalized account-number input. It is bounded and rate limited; it does not disclose ineligible targets, emails, KYC data, balances or other-tenant wallets.
- Positive and negative tests cover Client same-CBO rules, Branch Admin subtree rules, every other Admin role denial, self-transfer rejection, linked identities, multiple eligible wallets, frozen/closed wallets, changed membership, revoked actor, and quote/confirmation revalidation.
- Migration, uniqueness races, HTTP authorization and persistence checks run only against a named disposable PostgreSQL target. Existing seeded E2E identities are preserved. No test posts real or provider-backed funds.
- Mobile Client and Branch Admin transfer paths expose source, identifier search, all eligible wallet choices, amount, fee/total review, confirmation/authentication, and server-confirmed outcome. UI selection alone never implies success.

See the [production execution plan](../delivery/production-execution-plan-2026-11-20.md), [role matrix](../status/feature-matrix-2026-11-20.md), [onboarding specification](mobile-onboarding-consent-avatar-2026-11-20.md), and [mobile-only scope](mobile-only-launch-scope-2026-11-20.md).
