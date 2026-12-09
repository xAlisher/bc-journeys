---
id: j10.eth-approve
journey: j10-send-ethereum
step: eth-approve
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Approve the send."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person reaches the Signer.
2. Reads the request.
3. Approves with the password.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The Signer shows raw values (hex, wei) and asks for a 'Vault password', a third name for the Keystore password. |
| leads-on | Each approval first shows a 'Use this app?' prompt naming a permission (evm.signing.approve) and raw app ids. |

## Walkthrough
- 2026-12-09 Linux: The Signer lists the request, what is signed (chain, to, value, gas, fee at most) and its own decoding; approved with the password.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
