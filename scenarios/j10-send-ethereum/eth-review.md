---
id: j10.eth-review
journey: j10-send-ethereum
step: eth-review
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Check the send before it goes."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person reads what leaves, to whom and the most it can cost.
2. Confirms.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The review lists 'Nonce: 0', a term a newcomer doesn't know. |

## Walkthrough
- 2026-12-09 Linux: Review send: amount, recipient, network, total 'at most 0.01 ETH', fee, and 'Nothing is sent until it says yes'.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
