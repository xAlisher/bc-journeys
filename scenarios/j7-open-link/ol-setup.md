---
id: j7.ol-setup
journey: j7-open-link
step: ol-setup
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When a link opens an app I haven't set up, I want to land in its setup, so I know what to do first.
Card (read as is, no hints): "Open Storage from logos.co/basecamp and get it running."
Stop rule (effort clock, waits excluded): 5 minutes.

## Given
- The app installed but never opened (Storage on Windows; LEZ Wallet on Linux).

## Main path (intent, not UI)
1. Click the app's Load app link.
2. Follow the app's own setup to its end.
Postcondition: the app's setup is done.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Storage (Network Configuration, Guided) | Windows 2026-12-09 |
| V2 | LEZ Wallet (wallet setup) | Linux 2026-12-09 |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The link lands on the setup and it finishes | Setup needs a detour | The setup can't be finished | UX-FLOW-01 |

## Evidence to capture
ol-setup-01 where the link lands.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E).
