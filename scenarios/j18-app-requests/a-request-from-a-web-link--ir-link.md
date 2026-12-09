---
id: j18.ir-link
journey: j18-app-requests
step: ir-link
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-DOC-01]
---

## Task card
When a web page has a Basecamp link, I want clicking it to open the right thing in Basecamp, so I don't copy and paste.
Card (read as is, no hints): "Click the Basecamp link on this page."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- Basecamp 0.4.1 running; a basecamp://intent/ link.

## Main path (intent, not UI)
1. Person clicks the link.
2. Basecamp comes forward with the request.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Basecamp running, built-in intent | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The request opens in the running Basecamp |  |  |  |
| documented | Links are documented | Not documented |  | UX-DOC-01 |

## Walkthrough
- None yet.

## Evidence to capture
ir-link-01 result.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
