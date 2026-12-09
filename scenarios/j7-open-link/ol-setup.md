---
id: j7.ol-setup
journey: j7-open-link
step: ol-setup
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When the app needs setting up, I want it to walk me through.
Card (read as is, no hints): "Set the LEZ Wallet up."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 installed and opened once on a Mac (Apple silicon).
- Safari and Chrome with default settings; logos.co/basecamp open.
- LEZ Wallet installed, never set up.

## Main path (intent, not UI)
1. The wallet shows Set up your wallet.
2. Person creates a wallet: network, password, recovery phrase.
Postcondition: Accounts shows a public and a private account.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | LEZ Wallet, new wallet | 2026-12-09 run |
| V2 | Storage, Guided setup | 2026-12-09 run (seen only) |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: setup (expected 1 min).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Ends in a usable wallet |  | Setup fails | UX-FLOW-01 |

## Walkthrough
- Q1 Is each setup step clear? (understandable)

## Platform notes
No difference seen from Linux.

## Evidence to capture
[setup](../../evidence/2026-12-09/link/j7-mac-09-lez-wallet-setup.png) · [Storage setup](../../evidence/2026-12-09/link/j7-mac-06-storage-setup-from-link.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
