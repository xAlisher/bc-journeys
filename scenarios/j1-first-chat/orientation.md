---
id: j1.orientation
journey: j1-first-chat
step: orientation
version: 2
status: draft
applies_to: {basecamp: ">=0.4.2"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-FLOW-01, UX-NAV-01]
---

## Task card
When I have Basecamp open for the first time, I want to get the Chat app, so I can talk to someone.
Card (read as is, no hints): "Basecamp is installed and open. Get the Chat app and open it."
Stop rule (effort clock, waits excluded): 3 minutes or 2 dead ends.

## Given
- A fresh profile on the target Basecamp, at the home screen (where Install Basecamp ends). Chat is not installed.

## Main path (intent, not UI)
1. Person looks for Chat from the home screen.
2. Person opens the list of apps and finds Chat.
3. Person installs it (and its dependencies) and opens it from the sidebar.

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
