---
id: j15.btc-send
journey: j15-send-bitcoin
step: btc-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Send 0.0002 test BTC to this address."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person opens Send.
2. Enters the address and amount.
3. Picks a fee.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: 0.001 signet BTC showed after sync. Send: recipient (type shown), amount with sats, Send max, fee choices with a note that signet has no fee estimates. 0.0002 sent to the wallet's own address #1.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
