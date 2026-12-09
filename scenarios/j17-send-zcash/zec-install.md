---
id: j17.zec-install
journey: j17-send-zcash
step: zec-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install a Zcash wallet."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person finds the Zcash Wallet.
2. Installs it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The description is developer text ('Passwords and keys cross as SLOT arguments and return values only, never as properties'). |

## Walkthrough
- 2026-12-09 Linux: Zcash Wallet 0.2.0 sits in the last row of the Wallet category (393.1 MB listed). The Zebra node is ticked by default in the dialog; about 70 s.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
