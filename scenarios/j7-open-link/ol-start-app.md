---
id: j7.ol-start-app
journey: j7-open-link
step: ol-start-app
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When the app is installed, I want the link to open it straight away.
Card (read as is, no hints): "Click the Load app link again and get to the app."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.
- The linked app is installed.

## Main path (intent, not UI)
1. Person clicks Load app.
2. Basecamp opens the app in a tab.
Postcondition: The app is open.

## Extensions
1a. Basecamp closed: the browser starts it and the app opens (about 13 s). Seen 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Basecamp running | 2026-12-09 run |
| V2 | Basecamp closed | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: app open (expected 3 s; ceiling 30 s from closed).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The app opens | Needs a second click | Doesn't open | UX-FLOW-01 |

## Walkthrough
- Q1 Does the app open without more choices? (works)

## Platform notes
Cold start from Chrome took about 13 s.

## Evidence to capture
[opened](../../evidence/2026-12-09/link/j7-mac-08-lez-wallet-opened-by-link.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
