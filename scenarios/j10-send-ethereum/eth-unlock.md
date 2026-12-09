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
| understandable | The wallet says to unlock in the Keystore app, but Unlock opens the Signer, which asks for the 'Keystore password'. |

## Walkthrough
- 2026-12-09 Linux: After a restart the wallet showed '1 Keystore wallet is locked' with Unlock; that led through a 'Use this app?' prompt (raw ids) to the Signer, which asked for the Keystore password. Right after creation (16:25) the Signer had shown it already unlocked.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
