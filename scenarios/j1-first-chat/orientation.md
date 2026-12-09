---
id: j1.orientation
journey: j1-first-chat
step: orientation
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-FLOW-01, UX-NAV-01]
---

## Task card
When I open Basecamp for the first time, I want to see what I can do next, so I get to my first app without help.
Card (read as is, no hints): "You just installed Basecamp. Open it and find a way to chat with someone."
Stop rule (effort clock, waits excluded): 3 minutes or 2 dead ends.

## Given
- A fresh profile, Basecamp 0.4.1, nothing installed beyond what it bundles.

## Main path (intent, not UI)
1. Person opens Basecamp.
2. Person reads the first screen and follows its suggestion.
3. Person reaches the list of apps and sees Chat.

## Extensions
1a. 'Advanced setup' instead of Let's go: not run.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, Let's go | Run 2026-12-09 (Linux) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The first screen offers a next step |  | No next step | UX-FLOW-01 |
| works | The suggested step opens the app list |  |  |  |
| understandable | Tiles say what they lead to | Labels need guessing |  | UX-NAV-01 |
| leads-on | Chat is visible from the suggestion | Only by exploring | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they press Let's go rather than Advanced setup? (understandable)
- Q2 Will Discover Applications read as 'get apps'? (leads-on)

## Evidence to capture
orientation-01 first screen · -02 Welcome tab · -03 app list showing Chat.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
