---
id: j10.eth-done
journey: j10-send-ethereum
step: eth-done
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See that the send went through."
Stop rule (effort clock, waits excluded): Confirmation on the wait clock (about 12 s per block).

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
- 2026-12-09 Linux: Activity showed the send pending, then confirmed within a minute. Transaction 0xd3e9630ec3f55995e81b011f1823e7ba75229d5c37390d5a04f8e7113003ee2a (Sepolia), checked on-chain.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
