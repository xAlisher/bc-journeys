---
id: j11.kc-connect
journey: j11-keycard-signer
step: kc-connect
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-STAT-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When the apps are installed, I want Basecamp to see my card, so I can set it up.
Card (read as is, no hints): "Put your Keycard in the reader and get Basecamp to find it."
Stop rule (effort clock, waits excluded): 3 minutes or 2 dead ends without the guide.

## Given
- kc-install done. A PC/SC reader plugged in, the card in it (V1) or inserted after Keycard opens (V2).

## Main path (intent, not UI)
1. Person opens Keycard.
2. Basecamp shows that a card is in the reader and what state it is in.
Postcondition: the card is listed with its reader, and the person can tell whether it is new or already holds a wallet.

## Extensions
2a. The card already holds keys (reused card): shown as "Unknown wallet" with Add accounts and Card administration; Administration says "Private keys: present". -> kc-ready by factory reset first (see _journey 2a)
2b. The card is new (not set up): the Wallets tab says "No Keycard wallets added. Connect a Keycard reader...", although the header says CARD VIA READER; setup is only under Administration. -> kc-ready

## Wait clock
Expected wait under 5 s from opening Keycard to the card shown; ceiling 30 s (proposed).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Reader with a reused card (applet 3.1, keys present) | macOS run 2026-12-09 |
| V2 | Reader with a new card | macOS run 2026-12-09, after factory reset |
| V3 | Keycard Shell over USB instead of a reader | Not run |
| V4 | Reader plugged in but empty | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | rotate | rotate | rotate |
| V2 | must | must | must |
| V3 | rotate | rotate | rotate |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Keycard shows the card on open, no extra action | The card shows only on another tab | The card is never shown | UX-FLOW-01 |
| installs | n/a: nothing to install (reader drivers are the system's) | Needs a system driver the app doesn't name | No reader support on this system | UX-INST-01 |
| works | The card and its reader are listed within the wait ceiling | Needs re-seating or reopening the app | Never detected | UX-STAT-01 |
| understandable | The card's state (new, has a wallet) is said in plain words | A new card is described as missing ("Connect a Keycard reader") or as "Unknown wallet" | Nothing says a card was seen | UX-STAT-01, UX-WORD-01 |
| documented | A guide covers readers and the Shell | No guide | Guide wrong | UX-DOC-01 |
| leads-on | The screen offers the next action for that state (Set up card, Add accounts) | The next action is on another tab | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they open Keycard expecting to see the card? (yes)
- Q2 Will they notice the green CARD VIA READER badge? (findable)
- Q3 Will they read "Unknown wallet" or "No Keycard wallets added" as the state of their card? (understandable)
- Q4 Will they know what to do next? (leads-on)

## Evidence to capture
kc-connect-01 Keycard on open with the card in · -02 Administration details of the card.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
