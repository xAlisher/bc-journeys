---
id: j7.ol-confirm
journey: j7-open-link
step: ol-confirm
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-STAT-01]
---

## Task card
When the wallet shows a request from a link, I want to check it and confirm, so the payment goes out and I see it did.
Card (read as is, no hints): "Check the donation and send it."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.
Wait clock: the send, expected 30 s, ceiling 3 min (proposed).

## Given
- The step before passed: the wallet shows the request filled in.

## Main path (intent, not UI)
1. Read the request: who asked, network, recipient, amount.
2. Confirm and approve in the signer.
3. See that it was sent.
Postcondition: a transaction hash on the right network.

## Extensions
G. 0.4.1: not reachable; the request never arrives (see ol-prefilled). -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Ethereum Wallet, Sepolia | not run: blocked on ol-prefilled, Linux 2026-12-09 |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The send goes out | Needs a retry | No request to confirm | UX-FLOW-01 |
| understandable | The review says a link asked and what it costs | Jargon or raw units | | UX-STAT-01 |

## Evidence to capture
ol-confirm-01 the review · -02 the receipt.

## Change log
- v1 2026-12-09: first draft (lane L); not run, blocked behind ol-prefilled.
