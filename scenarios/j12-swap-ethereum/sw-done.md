---
id: j12.sw-done
journey: j12-swap-ethereum
step: sw-done
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See the UNI arrive."
Stop rule (effort clock, waits excluded): Confirmation on the wait clock.

## Main path (intent, not UI)
1. Person opens Activity.
2. Sees the swap confirmed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Uniswap › Activity: 'Swap 0.001 ETH for 0.00006 UNI', CONFIRMED, 'received 0.00006 UNI'. Transaction 0xd1ad19a4cbdc6fdf8384bc37dcd497466705dfb42037ff8190b53086268e2922 (Sepolia), status 1 on-chain.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
