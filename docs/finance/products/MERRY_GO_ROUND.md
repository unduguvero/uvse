# Merry-Go-Round (rotations)

**Baseline:** UVSE Finance and Grow v1.0 · 2026-11-27

## Profile and round (E/F/L)
Group can exist with one member; MGR requires two eligible active participants. One active rotation per member initially. Weekly/monthly initially. Profile holds group, schedule, default 500 contribution (governed override), default 100 penalty, accepted mandates and rules. Snapshot participant set, policy and schedule for each round. Server creates new auditable unbiased random permutation every round, persist once and lock at activation; no cherry-picking or repeated regeneration. Record algorithm/version, input set, outcome and audit; avoid exposing predictable randomness. Each participant receives one position. New participants enter next round, voluntary exit after current round and settlement. Changes to amount/penalty/rotation rules next round only. Fewer than two: complete/govern settlement then deactivate.

## Cycle
Create one obligation per participant and isolated pot per cycle, with expected pot = sum of individual MGR allocations under deterministic rounding. Individual KES 500 example 250 capital,125 savings,125 pot; 10 members = 1250 expected pot, not 5000. Hold installments until individual obligation full. Release payout automatically as soon as 100% pot funded and designated recipient's own obligation fully satisfied, even before deadline, after integrity/eligibility checks. Recipient condition is not waived by pot completeness. Clarify whether fully authorized fallback settlement meets the 'personally satisfy' requirement before implementing that edge as live payout; never bypass recipient check. Credit existing payout to restricted wallet under eligibility rules. One payout per cycle, atomically close payout with journal. Do not let previous incomplete cycle block next scheduled cycle. No mixing pools or obligations; pending previous payouts remain visible.

## Schedule and recovery
Worker opens cycles, sends reminders, auto-collects six hours before deadline (available eligible partial funds), assesses full penalty once after deadline, begins authorized fallback after notice/mandate, counts one strike per qualifying cycle. Three strikes create review, not automatic eviction. Group governance + CBO Admin confirmation; future MGR only, group membership independent. Preserve existing payout rights and obligations, settlement per agreement. Reset strikes next round unless review pending. See recovery and eviction specifications.

## Acceptance
Simulate 2+ and 1 member activation, eligibility across rotations, immutable random sequence, distinct rounds, partial allocations, early and blocked payout, duplicate worker payout, recipient unpaid, restricted recipient, delayed previous payout and new cycle, threshold and strike reset, governed exit, participant drop below two. Report per member/cycle contributions, pot progress, payout order, recovery, penalty and historical evidence.
