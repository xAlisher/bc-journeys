---
id: j1.keep-talking
journey: j1-first-chat
step: keep-talking
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-ERR-01, UX-STAT-01]
---

## Task card
When I restart Basecamp, I want Chat to just work again.
Card (read as is, no hints): "After restarting Basecamp, send another message."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Main profile with a membership from before; Basecamp restarted.

## Main path (intent, not UI)
1. Person opens Chat after the restart.
2. Chat connects.
Postcondition: Chat is Online.

## Extensions
1a. Chat shows Error and 'Waiting for connection...': closing and reopening the Chat tab fixes it. Seen 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Restart with membership | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: Online (expected 30 s, ceiling 2 min).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Online after a restart | Needs a reopen | Never | UX-STAT-01 |
| understandable | A plain error with a next step | A developer log line |  | UX-ERR-01 |

## Walkthrough
- Q1 Will they think of reopening the tab? (understandable)

## Platform notes
Old conversations after a restart: not checked on macOS.

## Evidence to capture
[error](../../evidence/2026-12-09/j1-macos/j1-mac-05-chat-error-after-restart.png) · [after reopen](../../evidence/2026-12-09/j1-macos/j1-mac-06-chat-online-after-reopen.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
