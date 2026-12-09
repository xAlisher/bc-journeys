---
id: j1.rln-fail-retry
journey: j1-first-chat
step: rln-fail-retry
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-ERR-01, UX-ERR-02, UX-STAT-01]
---

## Task card
When my free messaging membership failed, I want to try again, so I can send messages without paying.
Card (read as is, no hints): "Your messages don't seem to send. Get Chat working."
Stop rule (effort clock, waits excluded): 10 minutes or 2 restarts (waits for the allocator excluded).

## Given
- A fresh profile where the allocator's registration failed (the node's log says 'falling back to a funded registration').

## Main path (intent, not UI)
1. Person looks for a retry.
2. Person retries (today: restarts Basecamp).
3. The membership is granted and messages send.

## Extensions
2a. The retry fails the same way (sequencer refusal): 2a1 restart again. -> rejoin 3
2b. The allocator answers 'credential already used' (macOS 12-07): -> branch Fund the node's own payer account
3a. The restart moved group chats to Previous sessions: 3a1 a member re-adds the person.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Sequencer refused the allocator's registration | Run 2026-12-09 (Linux) |
| V2 | Allocator reply after the client's timeout | Run 2026-12-07 (macOS) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | A retry is offered where the failure shows | Only a restart, unprompted |  | UX-FLOW-01 |
| works | One retry gets the membership | More than one retry | No retry can |  |
| understandable | The failure and retry are explained | Raw or no text |  | UX-ERR-01, UX-ERR-02 |
| leads-on | Chats resume as they were | Groups need a re-add | No membership possible | UX-STAT-01 |

## Walkthrough
- Q1 Will they think of restarting Basecamp? (findable)
- Q2 Will they notice the group went read-only? (leads-on)

## Evidence to capture
rln-fail-retry-01 Chat while failed · -02 node log reason (text) · -03 after each restart · -04 group state after restart.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
