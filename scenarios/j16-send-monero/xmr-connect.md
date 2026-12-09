---
id: j16.xmr-connect
journey: j16-send-monero
step: xmr-connect
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Connect the wallet to the network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens the node setting.
2. Keeps the recommended node or picks one.
3. Saves.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Opens on stagenet, a test network, by default (picker: mainnet, stagenet, testnet, regtest). Create waits for 'Set up Node for stagenet'; Node defaults to Public sources, a node picked for you and the recommended privacy routing; reachable in about 20 s.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
