---
id: j16.xmr-wallet
journey: j16-send-monero
step: xmr-wallet
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Make a new wallet and keep its backup."
Stop rule (effort clock, waits excluded): 10 minutes of effort; sync on the wait clock.

## Main path (intent, not UI)
1. Person creates a wallet with a password.
2. Writes down its seed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The seed isn't shown at creation; the person is told to find it later under Settings › Show seed & keys. |

## Walkthrough
- 2026-12-09 Linux: Name, label and password twice. Synced to 100% in about 1.5 min, with progress shown. The seed is kept outside the repository.
- 2026-12-11 Windows: Restore phrase with restore height 2267500; synced through the own node in about 70 s.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
- v1 2026-12-11: Windows walkthrough added (lane N2); no change to the expectations.
