---
id: j7.ol-click
journey: j7-open-link
step: ol-click
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When I see an app I want on a web page, I want one click to bring it up in Basecamp.
Card (read as is, no hints): "On logos.co/basecamp, open the LEZ Wallet in Basecamp from the page."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.

## Main path (intent, not UI)
1. Person clicks Load app on an app card.
2. The browser asks to open Basecamp; person allows it.
Postcondition: Basecamp is in front.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Safari | 2026-12-09 run |
| V2 | Chrome | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: browser prompt (expected at once, ceiling 5 s); Basecamp in front (expected 2 s; from closed, about 13 s seen).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Load app is on each card | Only in a guide | No link | UX-FLOW-01 |
| works | Basecamp comes to the front | Needs a second click | Nothing happens | UX-FLOW-01 |
| understandable | The card or prompt says it opens Basecamp | Only the browser's generic prompt |  | UX-WORD-01 |

## Walkthrough
- Q1 Will they click Load app? (findable)
- Q2 Will they allow the browser prompt? (understandable)

## Platform notes
Safari: 'Do you want to allow this website to open LogosBasecamp?' (Always Allow, Cancel, Allow). Chrome: 'Open LogosBasecamp?' with a box to always allow logos.co.

## Evidence to capture
[Safari prompt](../../evidence/2026-12-09/link/j7-mac-01-safari-allow-prompt.png) · [Chrome prompt](../../evidence/2026-12-09/link/j7-mac-02-chrome-open-prompt.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
