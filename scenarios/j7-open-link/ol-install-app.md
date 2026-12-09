---
id: j7.ol-install-app
journey: j7-open-link
step: ol-install-app
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-INST-01, UX-FLOW-01, UX-WORD-01]
---

## Task card
When Basecamp offers the app a link needs, I want to install it and be taken to it.
Card (read as is, no hints): "Install the app the link asked for and open it."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.

## Main path (intent, not UI)
1. Person picks Install in the offer.
2. Applications opens with the install gate; person confirms.
3. The app installs.
Postcondition: The app is installed (and, ideally, open).

## Extensions
3a. The app doesn't open and the error comes back: person clicks the link again or Open. Seen 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Storage 3.1.0 (swaps storage_module) | 2026-12-09 run |
| V2 | LEZ Wallet 1.4.0 (adds lez_core 0.8.0) | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: install (expected 30 s, ceiling 3 min; 31 s and 45 s seen).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Signed, one confirmation | An untrusted-publisher or signer-change warning | Won't install | UX-INST-01 |
| works | The app opens after the install | Stays on Applications with an error | Install fails | UX-FLOW-01 |
| leads-on | Lands in the app | Person must click the link again |  | UX-FLOW-01 |

## Walkthrough
- Q1 Will they trust 'Install anyway' for an official app? (understandable)
- Q2 Will they know to click the link again? (leads-on)

## Platform notes
Same as Linux and Windows.

## Evidence to capture
[Storage gate](../../evidence/2026-12-09/link/j7-mac-04-install-storage-signer-swap.png) · [LEZ Wallet gate](../../evidence/2026-12-09/link/j7-mac-07-lez-wallet-install-gate.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
