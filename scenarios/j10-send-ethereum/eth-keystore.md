---
id: j10.eth-keystore
journey: j10-send-ethereum
step: eth-keystore
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Make a new account to send from, and keep its backup safe."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person opens the Keystore and chooses to create.
2. Backs up the recovery phrase and confirms it.
3. Picks an Ethereum account, names it, sets a password.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The 'CUSTODIAN' badge and the derivation paths in the account picker are jargon to a newcomer. |

## Walkthrough
- 2026-12-09 Linux: Keystore 0.2.0, four steps: the phrase stays hidden until 'Show recovery phrase', then words 4, 7 and 10 are confirmed; pick accounts (Ethereum or Bitcoin, index 0 to 4); name; password, with 'Keep an encrypted recovery source' offered. Account Ethereum 0 is 0xc3316F0fB14FE7aD44f2a074622502a0eAe32FB5. The phrase is kept outside the repository.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
