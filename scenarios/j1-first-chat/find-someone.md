---
id: j1.find-someone
journey: j1-first-chat
step: find-someone
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When I want to talk to a friend, I want to find them in Chat.
Card (read as is, no hints): "Start a chat with your friend."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), network on.
- A second Basecamp (fresh profile) on the same Mac plays the friend.
- The friend's address copied from their address card.

## Main path (intent, not UI)
1. Person picks New chat, Direct message.
2. Pastes the address and presses Create.
Postcondition: A conversation exists.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Address shared outside Basecamp | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: none.

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | A directory, invite link or QR |  | Only a 64-character address from outside | UX-FLOW-01 |

## Walkthrough
- Q1 How would they get the address? (findable)

## Platform notes
Same as Linux.

## Evidence to capture
[new DM](../../evidence/2026-12-09/j1-macos/j1-mac-07-new-dm-paste-address.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
