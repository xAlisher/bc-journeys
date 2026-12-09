---
id: j17.zec-source
journey: j17-send-zcash
step: zec-source
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Use the Zcash test network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person picks the network.
2. Chooses where the wallet reads the chain.
3. Saves.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| findable | The wallet opens on mainnet; testnet is in a small picker at the top right. |

## Walkthrough
- 2026-12-09 Linux: Picker: mainnet, testnet. For testnet the Node dialog defaults to Public sources and servers picked for you, with the recommended privacy routing; saved.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
