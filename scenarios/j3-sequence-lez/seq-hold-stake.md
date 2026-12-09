---
id: j3.seq-hold-stake
journey: j3-sequence-lez
step: seq-hold-stake
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: operator
rules: [UX-DOC-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When my node mines, I want to hold the sequencer minimum, so I can stake it.
Card (read as is, no hints): "Get 25 TestToken into one account of your node."
Stop rule (effort clock, waits excluded): 20 minutes or 3 dead ends without the guide (proposed: an operator step).

## Given
- The previous step's postcondition (step 1: j4 run-node, Online). Basecamp 0.4.1, Blockchain app 0.4.2, LEZ Wallet 1.4.0.

## Main path (intent, not UI)
Earn the minimum stake (25 TestToken), following the app first, then the guide 'Run a decentralised LEZ sequencer'.

## Grounding (2026-12-09)
The Mining tab caps auto-claim at 2 TestToken per target by default; No cap is a switch per target (2026-12-09). Nothing names the 25 minimum.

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
seq-hold-stake-01 the app or guide state that decided each check.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 run.
