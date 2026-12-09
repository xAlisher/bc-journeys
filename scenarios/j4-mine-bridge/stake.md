---
id: j4.stake
journey: j4-mine-bridge
step: stake
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-WORD-01]
---

## Task card
When my node holds tokens, I want it to stake them by itself, so it can propose blocks and earn.
Card (read as is, no hints): "Find out whether your node is staking and earning."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- empowering's postcondition: an account of the node holds TestToken.

## Main path (intent, not UI)
1. Person opens the node's overview.
2. Person reads where the node is: funded, aged, proposing, earning.
Postcondition: the person can say whether the node stakes and what it has earned.

## Extensions
1a. Freshly funded: Aged not ticked for up to two epochs (about 3.5 days each): a calendar wait, checkpoint it. Info text explains (2026-12-02).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Long-funded node, proposing | 2026-12-09 (stage track up to Earning, 19 vouchers) |
| V2 | Freshly funded node | 2026-12-02 on 0.4.0 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The stage track and Stake tile are on the Node tab | | | UX-STAT-01 |
| installs | Nothing to install | | | |
| works | The track matches the node (aged notes, vouchers) | Lags the node by more than a refresh | Wrong | UX-STAT-01 |
| understandable | Each stage says what it means and why it waits | A stage with no time estimate (nit) | | UX-WORD-01 |
| documented | The claim-rewards guide describes the track | | | UX-DOC-01 |
| leads-on | Wallet and Rewards are a tab away | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they notice the stage track? Q3 Will they read Aged and Proposing? Q4 Will they see Earning?

## Evidence to capture
stake-01 the Node tab with the stage track and Stake / Earned tiles.

## Change log
- v1 2026-12-09: first draft from the 2026-12-02 and 2026-12-09 runs.
