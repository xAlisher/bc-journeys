---
id: j7.ol-open
journey: j7-open-link
step: ol-open
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-WORD-01, UX-ERR-01]
---

## Task card
When Basecamp opens from a link, I want it to say what the link asks for.
Card (read as is, no hints): "After the click, tell what Basecamp wants you to do."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.
- The linked app is not installed.

## Main path (intent, not UI)
1. Basecamp comes to the front.
2. It shows an offer to install the app that handles the link.
Postcondition: The person knows the link wants an app installed.

## Extensions
2a. A 'Couldn't Load App' error shows with the offer, on top or behind. Seen 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Storage link, Safari | 2026-12-09 run |
| V2 | LEZ Wallet link, Chrome | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: offer shown (expected 2 s, ceiling 10 s).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| understandable | It says what the link asks, in plain words | Package names or a developer error | No explanation at all | UX-WORD-01 |
| works | One clear dialog | Two dialogs that compete | Nothing shown | UX-ERR-01 |

## Walkthrough
- Q1 Will they read 'storage_ui can handle this' as 'install Storage'? (understandable)

## Platform notes
Same dialogs as on Linux; the order of offer and error varied between clicks.

## Evidence to capture
[offer](../../evidence/2026-12-09/link/j7-mac-03-install-offer.png) · [error](../../evidence/2026-12-09/link/j7-mac-05-couldnt-load-app-after-install.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
