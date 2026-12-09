---
id: j15.btc-history
journey: j15-send-bitcoin
step: btc-history
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Tell the wallet this account is new."
Stop rule (effort clock, waits excluded): 2 minutes of effort; sync on the wait clock.

## Main path (intent, not UI)
1. Person answers whether the account has past payments.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: 'Is this account new?' → 'It's new: start from today'. Headers then load with a block count and percent.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
