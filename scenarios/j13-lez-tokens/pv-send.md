---
id: j13.pv-send
journey: j13-lez-tokens
step: pv-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: non-technical
rules: [UX-INST-01, UX-STAT-01, UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I want to pay someone privately, I want to send to their published keys, so only they can spend it.
Card (read as is, no hints): "Send 0.05 TestToken to the private keys you were given."
Stop rule (effort clock, waits excluded): 15 minutes or 3 dead ends (proof time is a wait, not effort).

## Given
- Basecamp 0.4.1 with LEZ Wallet 1.4.0 and lez_core 0.8.0 from the catalog, unlocked, synced to the testnet tip.
- A funded public account; the recipient's keys as JSON (nullifier_public_key, viewing_public_key).

## Main path (intent, not UI)
Send, Shielded, from the public account, paste the keys, set the amount, review the fee, send, wait for the result line.

## Grounding (2026-12-09)
Run on miner with the wallet's own keys group as recipient (deviation). Fee review before sending; proof about 17 minutes; Success line with the tx hash; the sequencer receipt said success.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Recipient keys from the same wallet | 2026-12-09 |
| V2 | Recipient keys from another wallet | Not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The app offers the action | Only a guide found by searching | Nothing in the apps or guides | UX-DOC-01 |
| installs | Signed catalog apps install and keep each other loading | A warning to click past | An install breaks another app | UX-INST-01 |
| works | The outcome shows on testnet within its wait ceiling | Past the ceiling, or a deviation needed | Can't happen from the apps | UX-STAT-01 |
| understandable | Each wait and amount is shown in plain words | A long wait with no estimate, or a stale number | The app says the wrong thing | UX-WORD-01 |
| documented | A current guide matches what the app shows | The guide covers the CLI only | No guide | UX-DOC-01 |
| leads-on | The result is usable in the next step | An extra hop not explained | The next step can't start | UX-FLOW-01 |
