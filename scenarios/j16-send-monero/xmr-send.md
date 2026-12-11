---
id: j16.xmr-send
journey: j16-send-monero
step: xmr-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Send 0.0002 test XMR to this address."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person opens Send.
2. Enters the address and amount.
3. Reviews and confirms.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The review reads 'Status: previewed' and 'Confirm and broadcast', with no warning that the address is the wallet's own. |

## Walkthrough
- 2026-12-09 Linux: 0.0005 stagenet XMR showed, unlocked. Send: address, amount, fee level, Review: amount, fee 0.00003034 XMR, total. Sent 0.0002 to the wallet's own address; no password was asked for an open wallet.
- 2026-12-11 Windows (own node): with the default 'Sending payments' route (through a public node, marked recommended) the send sat at 'Status: committing' for about 5 minutes, then failed with 'no connection to daemon'. Changing the route needs the wallet closed; 'Through your node' sent in about 30 s.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
- v1 2026-12-11: Windows walkthrough added (lane N2); no change to the expectations.
