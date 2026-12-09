---
id: j11.kc-unlock
journey: j11-keycard-signer
step: kc-unlock
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01, UX-ERR-01, UX-FLOW-01]
---

## Task card
When my card's accounts are added, I want the Signer to be able to use the card, so apps can ask it to sign.
Card (read as is, no hints): "Make your card's wallet ready for apps to use, then lock it again, then unlock it."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- kc-add done; the card in the reader; the Signer installed.

## Main path (intent, not UI)
1. Person opens the Signer and finds the card's wallet.
2. Person locks it, then unlocks it with the card's PIN.
Postcondition: the wallet shows its accounts and "Unlocked"; apps can ask for signatures.

## Extensions
1a. The wallet is already unlocked (Add accounts unlocked it): the Signer shows Lock. -> 2
2a. Wrong PIN: "Wrong PIN: 2 tries left", the field clears, the dialog stays. -> retry 2
2b. Three wrong PINs: -> branch Card locked: PIN blocked (kc-tries)

## Wait clock
Expected wait under 5 s per unlock; ceiling 30 s (proposed).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Card in the reader, right PIN | macOS run 2026-12-09 |
| V2 | One wrong PIN, then the right one | macOS run 2026-12-09 |
| V3 | Card not in the reader | Not run |
| V4 | After a Basecamp restart | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | must | must |
| V3 | rotate | rotate | rotate |
| V4 | must | must | must |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The wallet is on the Signer's Wallets tab with Unlock | It has to be hunted down | Not listed | UX-FLOW-01 |
| installs | n/a | n/a | n/a | |
| works | Unlock with the PIN shows its accounts; Lock hides them | Needs a retry or reopening | Can't unlock with the right PIN | UX-FLOW-01 |
| understandable | Same name for the wallet in Keycard and Signer; wrong PIN says tries left | Two names for one wallet ("Keycard 605d6e5a" vs "Keycard wallet b71855b2") | Wrong PIN gives no count | UX-WORD-01, UX-ERR-01 |
| documented | A guide covers the Signer | No guide | Guide wrong | UX-DOC-01 |
| leads-on | The unlocked screen says apps can now ask | The person has to guess what to do next | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they open the Signer to unlock? (maybe: Keycard's Done says "Apps can now use them")
- Q2 Will they find Unlock? (findable)
- Q3 Will they link "Keycard 605d6e5a" to the wallet named "Keycard wallet b71855b2" in Keycard? (understandable)
- Q4 Will they see it worked? ("Unlocked: ...", accounts shown)

## Evidence to capture
kc-unlock-01 Signer Wallets · -02 locked · -03 unlock dialog · -04 wrong PIN message · -05 unlocked.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
