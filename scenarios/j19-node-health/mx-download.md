---
id: j19.mx-download
journey: j19-node-health
step: mx-download
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-INST-03, UX-STAT-01]
---

## Task card
When I open Metrics the first time, I want it to fetch what it needs by itself, so it just works.
Card (read as is, no hints): "Open the app you installed."
Stop rule (effort clock, waits excluded): Wait ceiling 5 min.

## Given
- mx-install done.

## Main path (intent, not UI)
1. Person opens Metrics.
2. It downloads and starts its services, showing progress.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | First open | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Downloads are verified | Downloaded without a check | Fails | UX-INST-03 |
| understandable | Progress is shown |  |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
mx-download-01 progress · -02 running.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
