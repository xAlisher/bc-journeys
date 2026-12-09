---
id: j15.btc-receive
journey: j15-send-bitcoin
step: btc-receive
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
- 2026-12-09 Linux: Receive shows a QR, tb1qv3hchl8lluwdmygyvzxqvrxthzpns0z85fltpw as 'Receive address #0', New address (1 of 20 unused), and a payment request with an optional amount.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
