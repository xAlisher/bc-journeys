---
id: j7.ol-find
journey: j7-open-link
step: ol-find
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-INST-01]
---

## Task card
When a link names an app I don't have, I want Basecamp to find it for me.
Card (read as is, no hints): "Let Basecamp find the app the link needs."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.
- The app is in the official catalog.

## Main path (intent, not UI)
1. Basecamp looks the app up in its catalogs.
2. It offers that app.
Postcondition: The right app is offered.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Storage | 2026-12-09 run |
| V2 | LEZ Wallet | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: lookup (expected at once).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The right app is offered |  | No app found | UX-INST-01 |

## Walkthrough
- Q1 Is the offered app the one the card showed? (works)

## Platform notes
No difference from Linux.

## Evidence to capture
[offer](../../evidence/2026-12-09/link/j7-mac-03-install-offer.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
