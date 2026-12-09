---
id: j7.ol-back
journey: j7-open-link
step: ol-back
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When I finish an app's setup after following a link, I want to be where the link pointed, so I don't have to find it again.
Card (read as is, no hints): continues ol-setup.
Stop rule (effort clock, waits excluded): 1 minute.

## Given
- ol-setup's postcondition.

## Main path (intent, not UI)
1. Finish the setup.
Postcondition: the app's main screen (for an app link, the request is the app itself).

## Extensions
1a. A link that carries a request (a payment, say): not checked, no such link on logos.co/basecamp. -> end

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The person is where the link pointed | They must find it again | The request is lost | UX-FLOW-01 |

## Evidence to capture
ol-back-01 the screen after setup.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E).
