---
id: j17.zec-receive
journey: j17-send-zcash
step: zec-receive
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Get an address to be paid to privately."
Stop rule (effort clock, waits excluded): 2 minutes of effort.

## Main path (intent, not UI)
1. Person opens Receive.
2. Copies the shielded address or shows the QR.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The shielded address is cut in the middle on screen; only copy or the QR gives all of it. |

## Walkthrough
- 2026-12-09 Linux: Shielded tab: a unified address with QR and copy. Transparent tab: tmLnHnBJL3zXzh9YWNkjDK7cmzxCofDvQKJ, 'must be shielded before they can be spent'.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
