---
id: j12.sw-tokens
journey: j12-swap-ethereum
step: sw-tokens
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Pick the token you want."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens the token picker.
2. Finds the token they want.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: On Sepolia the token picker offers ETH, UNI and WETH, from the Uniswap list.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
