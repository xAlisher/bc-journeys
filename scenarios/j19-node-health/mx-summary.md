---
id: j19.mx-summary
journey: j19-node-health
step: mx-summary
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-STAT-01]
---

## Task card
When Metrics runs, I want a short summary of my node, so I see at a glance if it's fine.
Card (read as is, no hints): "Is your node healthy?"
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- mx-download done.

## Main path (intent, not UI)
1. Person reads the summary.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | With Delivery | Run 2026-12-09 |
| V2 | Storage only | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| understandable | Numbers and addresses are true and plain | Shown address differs from what listens |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
mx-summary-01 summary.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
