---
id: j4.bridge
journey: j4-mine-bridge
step: bridge
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-WORD-01, UX-STAT-01, UX-INST-01, UX-DOC-01, UX-FLOW-01, UX-ERR-01]
---

## Task card
When my node has earned tokens, I want them in my LEZ account, so I can use them in LEZ apps.
Card (read as is, no hints): "Move some of your node's tokens into your LEZ Wallet account."
Stop rule (effort clock, waits excluded): 15 minutes or 3 dead ends without the guide (proposed).

## Given
- empowering's postcondition: an L1 account holds TestToken; the node is Online.
- The LEZ Wallet is installed and unlocked, with a public account.

## Main path (intent, not UI)
1. Person looks for a way to send tokens to LEZ, in either app.
2. Person picks how much and which LEZ account.
3. Person confirms and sees the deposit submitted.
4. Wait for the credit: under 25 minutes on 2026-12-09, 7.5 to 11 hours in earlier runs (at L1 finality). Past the session: checkpoint the run (`status: waiting`).
5. Person sees the new balance in the LEZ Wallet.
Postcondition: the LEZ account's balance grew by the deposit.

## Extensions
1a. Released apps (2026-12-09): no bridge action; the Blockchain app's Wallet, Channel Deposit wizard. -> person picks whole notes (1b), ticks LEZ testnet, builds Metadata with the CLI per the guide. -> rejoin 3
1b. The notes are tiny mining rewards: many to tick, at most 32 per transaction. -> pick fewer, or Combine first (j4 2a).
3a. Metadata empty or wrong: submitted, notes spent, never credited (guide). Not run.
5a. LEZ to L1: Withdraw would revert (Withdraws are disabled in the current version of LEZ). -> end (2026-12-09)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Released apps, Channel Deposit wizard, metadata from the guide | 2026-12-09 (Blockchain app 0.4.2, LEZ Wallet 1.4.0) |
| V2 | Merged Bridge flow (LEZ app starts it) | 2026-12-02..06 with PR builds; not released |
| V3 | Withdraw LEZ to L1 | 2026-12-09: refused at fee review |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must, once released | must, once released |
| V3 | rotate | rotate |

## Expectations per check
Waits: inclusion on L1 (expected 1 min, ceiling 10 min); credit on LEZ (2026-12-09: under 25 minutes,
before L1 finality; earlier runs 7.5 to 11 hours, a calendar wait; pass if within 12 hours) (proposed).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | A bridge or deposit action named for LEZ in either app | Only a generic Channel Deposit form | No way in the apps | UX-WORD-01 |
| installs | Both apps install from the catalog, signed | An untrusted-publisher warning | Won't install | UX-INST-01 |
| works | Credited within the ceiling | Credited past it | Never credited | UX-STAT-01 |
| understandable | The person picks a LEZ account, not a code; the app says it arrives at finality | Hours of waiting with no word | A required field marked optional that only the CLI can fill | UX-WORD-01, UX-ERR-01 |
| documented | The bridge guide matches the released apps | Out of date in places | Its steps fail | UX-DOC-01 |
| leads-on | The LEZ Wallet shows the new balance | | Credited but not shown | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look for the way to LEZ in the LEZ Wallet first? (its Bridge tab only withdraws)
- Q2 Will they find Channel Deposit and know it is the bridge? (findable)
- Q3 Will they know what Metadata wants? (understandable)
- Q4 Will they know when it arrives? (understandable, leads-on)

## Evidence to capture
bridge-01 both apps' bridge entry points · -02 each wizard step · -03 the result with tx hash ·
-04 the LEZ balance before and after (resumed run).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 run (V1, V3) and the 2026-12-02..06 runs (V2).
