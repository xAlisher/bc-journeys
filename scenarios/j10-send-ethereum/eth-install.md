---
id: j10.eth-install
journey: j10-send-ethereum
step: eth-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install what you need to send ETH from Basecamp."
Stop rule (effort clock, waits excluded): 10 minutes of effort; downloads on the wait clock (expected about 1 min each).

## Main path (intent, not UI)
1. Person finds the Ethereum Wallet in Applications.
2. Installs it, and the apps it needs to hold keys and approve sends.
3. Opens the wallet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| installs | The Ethereum Wallet installs without the Keystore and Signer it needs; each is a separate install the person has to find. |
| understandable | The install dialog lists raw module ids and repository URLs (eth_rpc_module, logos-repo.json), not app names. |
| leads-on | The empty wallet says to add accounts in the 'Keys' or 'QR Wallets' app; the catalog has Keystore and no QR Wallets app. |

## Walkthrough
- 2026-12-09 Linux: Ethereum Wallet 0.2.0 is on the first screen of Applications (Logos Official), unsigned ('Not signed: nobody vouches for it'); installed in about 60 s with progress on the tile. Keystore, Signer and Ethereum RPC were installed separately.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
