---
id: j9.fa-start
journey: j9-first-app
step: fa-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-NAV-01, UX-WORD-01, UX-DOC-01]
---

## Task card
When I'm ready to build, I want to pick the quickest way to a first Basecamp app, so I don't start on the wrong guide.
Card (read as is, no hints): "Pick how you'll build your first Basecamp app: which guide, which template."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.

## Given
- j8 done. The docs' three ways in: Logos Scaffold, a core module by hand, a C++ UI module.

## Main path (intent, not UI)
1. Person compares the ways in.
2. Person picks Logos Scaffold for a first Basecamp app.
3. Person finds the template the guide starts from.
Postcondition: one template command in hand.

## Extensions
2a. The guides name four logos-module-builder releases for their templates (0.3.0 Scaffold, 0.3.1 Chat and Delivery, 0.3.2 core and C++ UI, 0.4.0 Storage) while 0.4.0 is the newest (2026-12-09). The person takes the one in the guide they follow. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Scaffold for a QML-only app | Run 2026-12-09 |
| V2 | A core module by hand | Not run |
| V3 | A C++ UI module | Not run as its own guide |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The pages that list the ways in list all three | One way in is missing from a list | | UX-NAV-01 |
| installs | (nothing installs here) pass | | | |
| works | The guides' links open | | | |
| understandable | The pages say which way in suits which app | The person has to infer it | | UX-WORD-01 |
| documented | The guides agree on one template release, the current one | They name different releases | | UX-DOC-01 |
| leads-on | The chosen guide starts from a template command | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they notice Scaffold when "Start building" doesn't list it? (findable)
- Q3 Will they know whether to pin 0.3.0, 0.3.1, 0.3.2 or 0.4.0? (understandable, documented)

## Evidence to capture
fa-start-01 the Start building list · -02 each guide's template line.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
