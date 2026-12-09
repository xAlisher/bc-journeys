---
id: j12.sw-keystore
journey: j12-swap-ethereum
step: sw-keystore
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Swap from your own account."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person has an account in the Keystore (j10).
2. Uniswap shows it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: The same Keystore account as j10 (Ethereum 0); Uniswap used it with no extra step.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
