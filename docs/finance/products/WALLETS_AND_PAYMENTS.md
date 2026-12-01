# Wallets and payments

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Operations (A/B/L)
Wallet provision idempotently per approved owner and purpose. Return available, held, pending, restricted and total with explicit definitions and currency; savings/capital/loans remain separate portfolio positions. Deposit, receive, send, withdraw, statements, verified destinations, receipts, account-number copy and search. Use provider abstraction, M-Pesa default; live disabled. Member transfers within same foundation between eligible wallets, zero fee, source authority and restrictions. Organizational outgoing transfers and withdrawals governed by executive request and independent approval. Incoming destination approval not required.

### Deposit
Create intent with amount and verified phone/destination context → initiate provider → pending → authenticate callback/verify settlement → atomically post ledger credit → receipt and notification. Failed initiation never credits money. Unknown result stays pending; reconcile using stable external reference. Duplicate callbacks no-op, conflicting callbacks create exception.

### Internal transfer
Resolve eligible recipient → preview amount and zero fee → challenge → source authorization or approval with reserved funds → recheck and atomic debit/credit → receipt. Do not leak unrelated accounts. Restricted members may receive but cannot send ordinary transfers. Governed reversal is compensating journal, not deletion.

### Withdrawal
Verify destination → quote fee (0 <=200 KES, 2% of full amount above 200; charged on top) → authorize total debit → approval if required, reserve amount+fee → provider intent → verified settlement → post once. KES 1,000 delivers 1,000 and debits 1,020. Fee revenue to platform fee account; provider costs separate. On definitive failure release reservation; ambiguous results remain pending and reconciled. Never charge a second fee on retry. Use exact approved rounding; do not hardcode unspecified provider limits. No external withdrawals for restricted members.

### Records and API
Account identifiers, source/destination, quote policy version, idempotency reference, status, reason, journal IDs, hold, provider attempt(s), receipt, reconciliation case. List/filter/search with pagination and stable ordering. Return available funds separately from reserved funds. Sandbox simulated provider uses labelled fixtures and no real network. See [providers](../operations/PAYMENT_PROVIDERS.md) and [reconciliation](../operations/RECONCILIATION.md).
