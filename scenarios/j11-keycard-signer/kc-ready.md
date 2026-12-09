---
id: j11.kc-ready
journey: j11-keycard-signer
step: kc-ready
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01, UX-FLOW-01, UX-ERR-01]
---

## Task card
When Basecamp sees my new card, I want to set it up with a PIN and a backup, so I can use it and recover it if I lose it.
Card (read as is, no hints): "Set up your new Keycard so it is protected and backed up."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- kc-connect done; the card is new (not set up), or was just factory-reset.
- The tester has a test PIN (6 digits), PUK (12 digits) and pairing password ready, stored outside the repo.

## Main path (intent, not UI)
1. Person chooses a PIN and confirms it.
2. Person chooses a PUK and confirms it.
3. Person sets the pairing password (or keeps the default).
4. Person pairs Basecamp with the card.
5. Person creates a recovery phrase, writes it down, and confirms some words.
6. The phrase's keys are loaded onto the card.
Postcondition: the card shows Private keys present; the person holds a written phrase; nothing of the phrase is stored on the computer.

## Extensions
3a. Setup ends with "Pair it if needed": 3a1 Pair this app, enter the same pairing password again. -> 5
5a. Import an existing phrase instead of creating one (Import recovery phrase). Not run.
5b. A confirm word is wrong: not run.

## Wait clock
Expected wait under 10 s for setup, pairing and loading each; ceiling 60 s (proposed).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | New card, own pairing password, 12-word phrase created | macOS run 2026-12-09 |
| V2 | Default pairing password ticked | Not run |
| V3 | Import an existing phrase | Not run |
| V4 | 24 words | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | must | must | must |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Setup starts from where the new card is shown | Only under the Administration tab, while Wallets says to connect a reader | Can't be started | UX-FLOW-01 |
| installs | n/a | n/a | n/a | |
| works | PIN, PUK, phrase and keys are on the card at the end | Needs a retry or an extra pairing step | Ends without keys on the card | UX-FLOW-01 |
| understandable | Each screen says what the secret is for, in plain words | A term is left unexplained (pairing password) or a heading reads as an error ("Name is empty", "Unknown wallet") | The person can't tell which secret to keep where | UX-WORD-01 |
| documented | A guide explains PIN, PUK, pairing and phrase | No guide | Guide wrong | UX-DOC-01 |
| leads-on | The end screen leads to adding accounts | "Done" with the next action left to the person | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look under Administration for setup? (no: Wallets is the open tab and says to connect a reader)
- Q2 Will they notice Set up card, then Pair this app, then Create recovery phrase as three separate actions? (findable)
- Q3 Will they know what a pairing password is and whether to keep the default? (understandable)
- Q4 Will they see the card is ready? (Private keys: present; "Recovery keys loaded. Add accounts...")

## Platform notes
- The phrase is shown only after a warning and Reveal; the confirm step asks 3 numbered words. Never put the phrase in evidence: blank it.

## Evidence to capture
kc-ready-01 setup steps (no digits visible) · -02 pairing · -03 reveal warning · -04 phrase screen (phrase blanked) · -05 confirm (words blanked) · -06 done.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
