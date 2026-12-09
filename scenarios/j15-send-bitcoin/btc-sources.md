---
id: j15.btc-sources
journey: j15-send-bitcoin
step: btc-sources
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Use the Bitcoin test network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens the network setting.
2. Picks the test network and where to read it.
3. Saves.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| findable | The wallet opens on mainnet; testnet4 and signet are reached only via the badge, then Customise in 'Connect to mainnet'. |

## Walkthrough
- 2026-12-09 Linux: Defaults kept for testnet4: Public sources and Bitcoin peers, with the recommended privacy routing. Saved; the wallet then said 'No Bitcoin accounts on testnet4'. Later switched to signet: the badge now opens a Network dialog with mainnet, testnet4 and signet at the top; 'Connect to signet' › Use recommended.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
