---
id: j7.ol-back
journey: j7-open-link
step: ol-back
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
After setup, I want to be back where the link wanted me.
Card (read as is, no hints): "Finish setup and see where you are."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.
- Setup just finished.

## Main path (intent, not UI)
1. The app shows its main screen.
Postcondition: The person is where the request would start.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | LEZ Wallet, link without a request | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: none.

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Lands where the request starts | Lands elsewhere | Request lost | UX-FLOW-01 |

## Walkthrough
- Q1 Do they know where they are? (understandable)

## Platform notes
The links on logos.co carry no request, so a prefilled request was not checked.

## Evidence to capture
[accounts](../../evidence/2026-12-09/link/j7-mac-10-lez-wallet-accounts.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
