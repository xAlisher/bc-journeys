---
id: j18.ir-choose
journey: j18-app-requests
step: ir-choose
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01]
---

## Task card
When several apps can answer, I want to pick one, so the right app does it.
Card (read as is, no hints): "Pick the app that should answer."
Stop rule (effort clock, waits excluded): 2 minutes of effort.

## Given
- Two installed apps that answer the same intent.

## Main path (intent, not UI)
1. The chooser lists the apps.
2. Person picks one.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Two providers | Not reachable 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| understandable | The chooser names the apps and the request |  |  | UX-WORD-01 |

## Walkthrough
- None yet.

## Evidence to capture
ir-choose-01 chooser.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
