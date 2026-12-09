---
id: j16.xmr-done
journey: j16-send-monero
step: xmr-done
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See the payment in activity."
Stop rule (effort clock, waits excluded): Confirmation on the wait clock (about 2 min per block).

## Main path (intent, not UI)
1. Person opens Activity.
2. Sees the payment confirmed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Activity: pending at once, then 'to yourself · fee 0.00003034 XMR, 3 conf (locked)' within 2 min. Transaction 9f218199c9ef43166db1da6cd05f2051ac114614468049bef20f1b9539988a9d.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
