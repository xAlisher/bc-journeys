---
id: j8.bfb-choose
journey: j8-build-for-basecamp
step: bfb-choose
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-NAV-01, UX-FLOW-01, UX-DOC-01]
---

## Task card
When I want to build something for Basecamp, I want to know which guide fits my idea, so I start on the right one.
Card (read as is, no hints): "You want to build your first app for Basecamp. Starting at docs.logos.co, find the guide you will follow."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.

## Given
- A browser at https://docs.logos.co/get-started/choose-your-path (the docs' own start page for picking a path).

## Main path (intent, not UI)
1. Person narrows the path to Developer.
2. Person reads the integration overview the page points developers to.
3. Person picks one way in: Logos Scaffold, a core module by hand, or a C++ UI module.
Postcondition: the person has one guide open and knows why it fits.

## Extensions
2a. "Start building" on the integration page lists the core module, C library and C++ UI module guides, not Logos Scaffold (2026-12-09). 2a1 the person finds Scaffold under "Build an app" in the navigation. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Start at Choose your path, Developer | Run 2026-12-09 |
| V2 | Start at Integrate Logos into your application | The tip on Choose your path links it; run 2026-12-09 |
| V3 | Start from the docs search | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The start page leads to every way in within two links | A way in is only in the navigation, not on the pages that list them | No page names a way in | UX-NAV-01 |
| installs | (nothing installs here) pass | | | |
| works | Every link on the way opens its page | A link is broken or loops | The guide pages don't load | UX-NAV-01 |
| understandable | The pages say which way in fits which kind of app (Basecamp app, headless service, wrapped C library) | The ways in are listed without saying when to pick which | | UX-WORD-01 |
| documented | The pages are marked for the current release | Marked for an older release | | UX-DOC-01 |
| leads-on | The chosen guide starts with what to install | The person has to search for the tools | | UX-FLOW-01 |

## Walkthrough
- Q1 Will a builder start at Choose your path? (it is the docs' "Your path" tab)
- Q2 Will they notice Logos Scaffold is a way in when the integration page doesn't list it? (findable)
- Q3 Will they link "Build an app" (the navigation section) with Logos Scaffold? (understandable)
- Q4 Will they know they have picked the right guide? (understandable)

## Evidence to capture
bfb-choose-01 Choose your path · -02 the integration page's Start building list · -03 the guide picked.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
