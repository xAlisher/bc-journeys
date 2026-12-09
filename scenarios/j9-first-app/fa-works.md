---
id: j9.fa-works
journey: j9-first-app
step: fa-works
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When my app is installed, I want to open it and see my change, so I know it's really mine running.
Card (read as is, no hints): "Open your app in Basecamp and check it shows what you wrote."
Stop rule (effort clock, waits excluded): 3 minutes or 2 dead ends.

## Given
- fa-load done; the template's text changed to the person's own.

## Main path (intent, not UI)
1. Person opens the app from the sidebar.
2. Person sees their own text and the app's button.
Postcondition: the person's build runs in a released Basecamp, and they know where to go to share it.

## Extensions
None seen on 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | QML-only template app | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The app is in the sidebar under its name | | | UX-NAV-01 |
| installs | (installed in fa-load) pass | | | |
| works | It opens and shows the change | | It won't open | |
| understandable | It looks like a Basecamp app | (cosmetic: a note on pass) | | |
| documented | The guide says what the person should see | | | UX-DOC-01 |
| leads-on | The guide points to how to get the app to other people | Nothing says how to share it | | UX-FLOW-01 |

## Walkthrough
- Q4 Will they see it worked? (their text on screen)
- Q1 for the next journey: will they know how to share it? (leads-on)

## Evidence to capture
fa-works-01 the app open in the released Basecamp.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
