---
id: j12.sw-quote
journey: j12-swap-ethereum
step: sw-quote
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See what you would get for 0.001 ETH."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person enters an amount.
2. Reads the quote and its costs.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | 'Fee: Market < 0.01 gwei' is a gas price; the quote doesn't say what the swap costs in ETH. |

## Walkthrough
- 2026-12-09 Linux: Without funds, 0.001 ETH quotes 0.00006 UNI, with the rate, minimum received, price impact 0.01%, route (Uniswap V3, 0.01% pool) and 0.5% max slippage. The button reads 'Insufficient ETH balance'.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
