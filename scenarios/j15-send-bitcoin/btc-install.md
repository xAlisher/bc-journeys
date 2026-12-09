---
id: j15.btc-install
journey: j15-send-bitcoin
step: btc-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install a Bitcoin wallet."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person finds the Bitcoin Wallet.
2. Installs it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The install dialog ticks 'Bitcoin Node (local)' by default and lists raw module ids, with no word on what the node costs. |

## Walkthrough
- 2026-12-09 Linux: Bitcoin Wallet 0.2.0, listed under All and Wallet; about 60 s. Bitcoin Node (local) 0.2.1 came with it because it was ticked; it was left unused.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
