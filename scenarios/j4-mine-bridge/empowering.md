---
id: j4.empowering
journey: j4-mine-bridge
step: empowering
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When my node is online, I want it to earn test tokens, so I have something to move to LEZ.
Card (read as is, no hints): "Make your node earn tokens and show where they land."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- run-node's postcondition: the node is Online.
- V1: nothing mined yet. V2: a node that has mined for days (2026-12-09 testbed: 1013 claims).

## Main path (intent, not UI)
1. Person turns mining on.
2. The node finds tickets; auto-claim pays them to an account the person picked.
3. Person sees the balance grow in the Wallet tab.
Postcondition: an account holds claimed TestToken.

## Extensions
2a. Every auto-claim target is at its cap: the Mining tab says nothing is claiming and why. -> person raises the cap or turns on No cap, rejoin 2 (2026-12-03; No cap seen 2026-12-09)
2b. Mining off: "On, but there is nothing to claim until mining is running." -> rejoin 1 (2026-12-09)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh node, first claim | 2026-12-03 on 0.4.1 |
| V2 | Long-mined node, many tiny notes | 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |

## Expectations per check
Waits: first ticket (expected minutes to hours with one thread: a calendar wait if it runs past the
session) (proposed); a claim lands in the next blocks (expected 1 min, ceiling 10 min) (proposed).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Mining and claiming are in the Blockchain app | Behind a mislabelled button | Not reachable | UX-WORD-01 |
| installs | Nothing more to install | An update stops the running node | | UX-INST-01 |
| works | Claims pay the picked account | Pays another account | No claim lands | UX-STAT-01 |
| understandable | Ready to claim means one thing everywhere | Two tabs count different things under one name | | UX-WORD-01 |
| documented | The claim-rewards guide matches | Out of date in places | Its steps fail | UX-DOC-01 |
| leads-on | The earned balance can be moved on in one go | Tiny notes cap what one transfer carries | Earned tokens can't move | UX-FLOW-01 |

## Walkthrough
- Q1 Will they want mining after Online? (run-node leads-on)
- Q2 Will they find mining behind Fund? (findable)
- Q3 Will they read Ready to claim the same on both tabs? (understandable)
- Q4 Will they see the balance grow? (understandable, leads-on)

## Evidence to capture
empowering-01 Mining tab with auto-claim · -02 Node tab Ready to Claim · -03 Wallet balance.

## Change log
- v1 2026-12-09: first draft from the 2026-12-03 and 2026-12-09 runs.
