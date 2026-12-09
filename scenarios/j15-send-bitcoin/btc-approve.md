---
id: j15.btc-approve
journey: j15-send-bitcoin
step: btc-approve
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Approve the send."
Stop rule (effort clock, waits excluded): 5 minutes of effort (the app allows 60 s).

## Main path (intent, not UI)
1. Person reviews the send.
2. Approves it in the Signer.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | To its own address the wallet says 0.00020141 BTC leaves; the Signer says only the fee does. It ends 'through Kyoto's peers'. |
| leads-on | Each approval first shows a 'Use this app?' prompt naming a permission (evm.signing.approve) and raw app ids. |

## Walkthrough
- 2026-12-09 Linux: Review warns approval must come within 60 s. The Signer shows change and receive paths, 'Everything comes back to this wallet; you pay only the 141-sat fee'. Approved with the password.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
