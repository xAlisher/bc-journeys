---
id: j12.sw-approve
journey: j12-swap-ethereum
step: sw-approve
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Approve the swap."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person reaches the Signer.
2. Approves with the password.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The Signer shows the swap's call data as raw hex; only the requester's claimed purpose is in words. |
| leads-on | Each approval first shows a 'Use this app?' prompt naming a permission (evm.signing.approve) and raw app ids. |

## Walkthrough
- 2026-12-09 Linux: Purpose (claimed by the requester): 'Swap 0.001 ETH for at least 0.0000652… UNI on Uniswap'. Approved with the password.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
