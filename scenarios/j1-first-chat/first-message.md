---
id: j1.first-message
journey: j1-first-chat
step: first-message
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-INST-01, UX-STAT-01]
---

## Task card
When the chat is open, I want my message to arrive.
Card (read as is, no hints): "Send your friend a message and get a reply."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), network on.
- A second Basecamp (fresh profile) on the same Mac plays the friend.

## Main path (intent, not UI)
1. Person types and sends.
2. The friend sees it and replies.
Postcondition: Both sides show both messages.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Two profiles on one Mac | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: delivery (expected 5 s, ceiling 1 min; seconds seen).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Chat installs signed | Install anyway |  | UX-INST-01 |
| works | Delivered both ways | Delayed or lost | Never | UX-STAT-01 |

## Walkthrough
- Q1 Do they trust that it was delivered? (understandable)

## Platform notes
Chat install in the fresh profile took about 90 s.

## Evidence to capture
[sent](../../evidence/2026-12-09/j1-macos/j1-mac-08-first-message-sent.png) · [received](../../evidence/2026-12-09/j1-macos/j1-mac-09-received-and-reply.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
