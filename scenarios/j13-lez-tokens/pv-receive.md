---
id: j13.pv-receive
journey: j13-lez-tokens
step: pv-receive
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: non-technical
rules: [UX-INST-01, UX-STAT-01, UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When someone sent to my published keys, I want the money in my private account, so I can spend it.
Card (read as is, no hints): "Get the 0.05 TestToken someone sent you privately into your account."
Stop rule (effort clock, waits excluded): 15 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 with LEZ Wallet 1.4.0 and lez_core 0.8.0 from the catalog, unlocked, synced to the testnet tip.
- pv-send succeeded to keys this wallet holds.

## Main path (intent, not UI)
Sync, find the incoming transfer, receive it, see the balance.

## Grounding (2026-12-09)
Run on miner: after a full sync to the tip the account under the recipient keys stayed at 0; the app and lez_core 0.8.0 have no pending list or receive. The guide's receive step is CLI (wallet pending receive).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Recipient in Basecamp | 2026-12-09 |
| V2 | Recipient on the CLI | Guide; not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The app offers the action | Only a guide found by searching | Nothing in the apps or guides | UX-DOC-01 |
| installs | Signed catalog apps install and keep each other loading | A warning to click past | An install breaks another app | UX-INST-01 |
| works | The outcome shows on testnet within its wait ceiling | Past the ceiling, or a deviation needed | Can't happen from the apps | UX-STAT-01 |
| understandable | Each wait and amount is shown in plain words | A long wait with no estimate, or a stale number | The app says the wrong thing | UX-WORD-01 |
| documented | A current guide matches what the app shows | The guide covers the CLI only | No guide | UX-DOC-01 |
| leads-on | The result is usable in the next step | An extra hop not explained | The next step can't start | UX-FLOW-01 |
