---
id: j19.mx-keep
journey: j19-node-health
step: mx-keep
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-STAT-01]
---

## Task card
When I've changed a dashboard, I want my change kept after a restart, so my setup stays mine.
Card (read as is, no hints): "Change a dashboard, restart Basecamp, check your change is still there."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Given
- mx-dashboards done; Grafana login admin/admin.

## Main path (intent, not UI)
1. Person edits a dashboard and saves.
2. Person restarts Basecamp and opens Metrics.
3. The change is there.

## Extensions
1a. The edited dashboard is a bundled one: the edit is put back on restart. -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | New own dashboard | Run 2026-12-09 |
| V2 | Edit to a bundled dashboard | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | All changes survive | Bundled edits reverted | Nothing survives |  |
| understandable | Says which dashboards are replaced | Silent |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
mx-keep-01 before restart · -02 after.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
