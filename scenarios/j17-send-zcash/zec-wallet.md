---
id: j17.zec-wallet
journey: j17-send-zcash
step: zec-wallet
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Make a new wallet and keep its backup."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person creates a wallet with a password.
2. Writes down its recovery phrase.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The phrase isn't shown at creation, and a 'SERVERS DEGRADED' badge appears with no explanation. |

## Walkthrough
- 2026-12-09 Linux: Name and password twice; created in seconds from the current block (4,718,715). The 24-word phrase shows under Settings after the password, with Hide; kept outside the repository.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
