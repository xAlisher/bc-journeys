---
id: j10.eth-unlock
journey: j10-send-ethereum
step: eth-unlock
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Make your new account ready to approve sends."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens the Signer.
2. Unlocks the Keystore wallet with its password, or finds it unlocked.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The Signer says 'Rename or remove it in the Keys app'; the app is called Keystore. |

## Walkthrough
- 2026-12-09 Linux: Signer 0.2.1, installed separately. Its Wallets tab already showed the Keystore wallet unlocked right after it was created, with Lock all.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
