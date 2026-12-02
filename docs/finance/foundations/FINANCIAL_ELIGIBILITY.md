# Financial eligibility and activation

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Approved gates (A01–A06, L05, L10–L12)
KYC completion and activation fee enforcement are independent Branch Admin settings, off by default. Existing members receive advance notice and a configurable grace period beginning at notified effective date. New members may onboard/login and access ordinary nonfinancial features even if requirements outstanding. KYC reviewers: authorized Branch Admin/delegate; use approved verification status, not document upload alone. Administrative exemption is evaluated in administrative capacity; dual-role member activity uses member rules.

Activation fee KES 600; accept installments, hold until fully funded, then allocate KES 300 Mission Support and KES 300 Registration. No referral commission. Permit wallet payment even when ordinary outgoing transfers restricted. Fee and KYC satisfaction recorded independently; toggles do not delete history. Branch isolation required. Mandatory provider/legal KYC is independent and cannot be disabled by optional flags.

| Action after grace when any enabled requirement unsatisfied | Outcome |
|---|---|
| Login, onboarding, view wallet, browse Grow/Community, nonfinancial program | allow |
| Deposit, receive eligible transfers | allow subject to mandatory compliance |
| Pay activation fee from wallet, settle existing obligations including repayments | allow scoped exception |
| Existing MGR payout, matured savings, previously approved disbursement/redemption | credit restricted wallet |
| Ordinary outgoing transfer, external withdrawal | deny |
| New Grow financial commitment, new share redemption/loan request | deny |

Backend evaluates operation classification, current membership, policy snapshot/effective time, grace, requirements, approved prior commitments and other holds. Do not treat restriction as a freeze on inbound credit. Prevent bypass via alternate endpoint, worker, provider adapter or administrative impersonation. Exceptions limited to genuine obligations with immutable references and prior approval where required; never permit arbitrary outgoing movement via obligation label. Show reasons and next steps. Review policy changes affecting existing approved requests and record decision. Test all four toggle combinations, grace boundaries, branch change, role capacity, partial activation, exact fee split, incoming credits and deny-by-default new commitments.
