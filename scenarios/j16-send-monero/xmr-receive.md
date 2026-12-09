---
id: j16.xmr-receive
journey: j16-send-monero
step: xmr-receive
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Get an address to be paid to."
Stop rule (effort clock, waits excluded): 2 minutes of effort.

## Main path (intent, not UI)
1. Person opens Receive.
2. Copies the address or shows the QR.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Receive shows the address, a QR, a payment URL with an optional amount, and subaddresses.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
