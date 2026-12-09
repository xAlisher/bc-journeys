---
id: j1.rln-membership
journey: j1-first-chat
step: rln-membership
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-STAT-01]
---

## Task card
When I open Chat, I want it ready to send without doing anything.
Card (read as is, no hints): "Open Chat and wait until you can send."
Stop rule (effort clock, waits excluded): 10 minutes (wait clock separate).

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), network on.
- A second Basecamp (fresh profile) on the same Mac plays the friend.
- Chat 0.4.0 just installed in the fresh profile.

## Main path (intent, not UI)
1. Person opens Chat.
2. Chat connects and the node gets its membership on its own.
Postcondition: Chat says Online and messages go through.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: Online (expected 2 min, ceiling 15 min; about 95 s seen); membership on chain (not shown).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Sendable within the ceiling | Past the ceiling | Never | UX-STAT-01 |
| understandable | Progress shown while waiting | Nothing shown |  | UX-STAT-01 |

## Walkthrough
- Q1 Do they know when they can send? (understandable)

## Platform notes
Online at 16:23:52, 95 s after Chat opened; messages worked from 16:27.

## Evidence to capture
[online](../../evidence/2026-12-09/j1-macos/j1-mac-04-chat-online.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
