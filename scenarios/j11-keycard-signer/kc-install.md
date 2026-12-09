---
id: j11.kc-install
journey: j11-keycard-signer
step: kc-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-INST-01, UX-INST-02, UX-WORD-01, UX-FLOW-01]
---

## Task card
When I've got a Keycard and a reader, I want the apps that use it, so I can put my keys on the card.
Card (read as is, no hints): "You have a Keycard and a reader. Get what you need in Basecamp to use it."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- Basecamp 0.4.1 open on the home screen, the default catalog reachable.
- V1: Keycard and Signer not installed. V2: an older Keycard (0.2.0 from before the Signer existed) already installed.

## Main path (intent, not UI)
1. Person finds Keycard among the apps and installs it.
2. Person learns that the Signer is needed too, and installs it.
Postcondition: Keycard and Signer open from the sidebar; signer_manager_module and keystore_module are installed.

## Extensions
1a. Keycard is already installed but older: the tile says Reinstall; its detail lists signer_manager_module and keystore_module as Install. 1a1 Reinstall anyway. -> rejoin 2
1b. The install dialog warns "Not everything here is from a publisher you trust" (all packages unsigned): 1b1 Install anyway. -> continue

## Wait clock
Expected wait 30-60 s per app, progress on the tile and "Installing... N packages" in the panel; ceiling 3 min (proposed).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, nothing Keycard-related installed | Not run |
| V2 | Keycard 0.2.0 installed before the Signer existed (Reinstall pulls the new deps) | macOS run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Keycard and Signer are on the first screen of Applications, or one search away | The Signer has to be guessed: nothing in Keycard's detail names it | Either can't be found | UX-FLOW-01 |
| installs | Each installs from the default catalog with its dependencies in one confirmation | Two separate installs the person has to know about | An install fails | UX-INST-01, UX-INST-02 |
| works | Both open from the sidebar | Opens only after a restart | Won't open | UX-INST-01 |
| understandable | Dialogs name apps in plain words | Raw module ids or a counter that contradicts the list ("0 / 5" with 3 installed) | Nothing says what is installed | UX-WORD-01 |
| documented | A guide names both apps | No guide on docs.logos.co | The guide is wrong | UX-DOC-01 |
| leads-on | Keycard opens on a screen that says what to do with the card | The person has to find the next screen alone | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look for "Keycard" in Applications? (yes, it is on the first screen)
- Q2 Will they know they also need the Signer? (findable: Keycard's detail lists signer_manager_module, not the Signer app)
- Q3 Will they read "Reinstall" as "update"? (understandable)
- Q4 Will they see both are ready? (tile says Installed; sidebar gains both icons)

## Evidence to capture
kc-install-01 Applications grid · -02 Keycard detail with required packages · -03 the unsigned warning · -04 installed state · same for the Signer.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
