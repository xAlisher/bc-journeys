---
id: j18.ir-remember
journey: j18-app-requests
step: ir-remember
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-STAT-01]
---

## Task card
When I always want the same app, I want to say so once, so I'm not asked every time.
Card (read as is, no hints): "Do it."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- A request from ir-choose.

## Main path (intent, not UI)
1. Person acts.
2. The outcome happens.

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
| works | The outcome happens |  |  |  |

## Walkthrough
- None yet.

## Evidence to capture
ir-remember-01 screen.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
