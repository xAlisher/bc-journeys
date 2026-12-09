---
id: j3.seq-bridge-stake
journey: j3-sequence-lez
step: seq-bridge-stake
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: operator
rules: [UX-DOC-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When I hold the minimum, I want it in a LEZ public account my sequencer controls, so I can stake it.
Card (read as is, no hints): "Move 25 TestToken to the LEZ account your sequencer will stake from."
Stop rule (effort clock, waits excluded): 20 minutes or 3 dead ends without the guide (proposed: an operator step).

## Given
- The previous step's postcondition (step 1: j4 run-node, Online). Basecamp 0.4.1, Blockchain app 0.4.2, LEZ Wallet 1.4.0.

## Main path (intent, not UI)
Move the stake to a LEZ public account, following the app first, then the guide 'Run a decentralised LEZ sequencer'.

## Grounding (2026-12-09)
Same bridge as j4 bridge (see that scenario); the account is the sequencer CLI wallet's stake-funding-account, not the Basecamp LEZ Wallet's.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Public testnet, Linux | 2026-12-09 (apps and guide) |
| V2 | Local network from the guide's debug config | Guide; not run |

## Expectations per check
Calendar waits: bridge finality (about 10 h), accreditation (guide: minutes), a turn (not stated): checkpoint them.

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The app or a linked guide leads here | Only a guide found by searching | Nothing | UX-DOC-01 |
| installs | Nothing to build | Builds from source with cargo | The build fails | UX-INST-01 |
| works | The step's outcome happens on testnet | Past its wait ceiling | Can't happen on testnet | UX-STAT-01 |
| understandable | The app or guide says what it needs and why | Needs unstated knowledge | | UX-WORD-01 |
| documented | The guide matches the live testnet | Out of date in places | Its steps fail on testnet | UX-DOC-01 |
| leads-on | The next step is reachable | | Stuck here | UX-FLOW-01 |

## Evidence to capture
seq-bridge-stake-01 the app or guide state that decided each check.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 run.
