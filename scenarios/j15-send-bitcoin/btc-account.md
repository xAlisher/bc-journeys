---
id: j15.btc-account
journey: j15-send-bitcoin
step: btc-account
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Open a Bitcoin account you hold the keys to."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person adds a Bitcoin account in the Keystore.
2. Picks it in the wallet.
3. Approves it in the Signer.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The Keystore lists mainnet bc1 addresses for Bitcoin unless 'Test networks' is ticked; nothing ties it to the wallet's testnet4. |
| leads-on | Opening asks 'Use this app?' with raw ids (bitcoin_wallet_ui, evm_signer_ui) before the Signer approval. |

## Walkthrough
- 2026-12-09 Linux: The empty state points to the Keystore or Keycard. Keystore › Add accounts (asks for the recovery source password), Bitcoin, Test networks, index 0 (m/84'/1'/0'). In the wallet, the Signer asked to open a 'native segwit, test chain' wallet on testnet4, its reason marked 'claimed by the requester'; approved.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
