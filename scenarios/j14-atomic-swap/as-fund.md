---
id: j14.as-fund
journey: j14-atomic-swap
step: as-fund
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Put test ETH on the swap app's address."
Stop rule (effort clock, waits excluded): Transfer on the wait clock.

## Main path (intent, not UI)
1. Person sends test ETH to the address in Setup.
2. Sees the balance in the header.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Funded by the j10 send (0.01 SepoliaETH, transaction 0xd3e9630ec3f55995e81b011f1823e7ba75229d5c37390d5a04f8e7113003ee2a); after a restart the app's header showed 0.01 ETH, and its settings had been kept.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
