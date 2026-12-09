---
id: j15.btc-done
journey: j15-send-bitcoin
step: btc-done
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See that the send went through."
Stop rule (effort clock, waits excluded): Confirmation on the wait clock (signet blocks about 10 min, this one 14).

## Main path (intent, not UI)
1. Person opens Activity.
2. Sees it confirmed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Activity listed '0.0002 BTC to yourself · fee 141 sats', 'sent · not confirmed', with Speed up. The block came at 19:03; the row said '1 confirmation' after pressing Refresh. Transaction 7d987419bc6df732dba91fc38a6f11fb288063f6bf997144d23ddd864aa0ee2b (signet).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
