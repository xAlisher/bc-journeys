---
id: j19.mx-dashboards
journey: j19-node-health
step: mx-dashboards
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-NAV-01]
---

## Task card
When I want detail, I want the dashboards in my browser, so I can dig in.
Card (read as is, no hints): "Open the detailed dashboards."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- mx-download done.

## Main path (intent, not UI)
1. Person opens Grafana.
2. The Delivery and Modules dashboards show data.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | With Delivery | Run 2026-12-09 |
| V2 | Without Delivery ('No data') | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Dashboards show data |  |  |  |

## Walkthrough
- None yet.

## Evidence to capture
mx-dashboards-01 each dashboard.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
