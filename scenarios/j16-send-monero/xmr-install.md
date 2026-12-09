---
id: j16.xmr-install
journey: j16-send-monero
step: xmr-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install a Monero wallet."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person finds the Monero Wallet.
2. Installs it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The app description is developer text ('password crosses as a SLOT argument only, never as a property'). |

## Walkthrough
- 2026-12-09 Linux: Monero Wallet 0.2.0 in the Wallet category; Monero Node is ticked by default in the dialog; about 60 s.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
