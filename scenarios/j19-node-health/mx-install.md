---
id: j19.mx-install
journey: j19-node-health
step: mx-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-INST-01, UX-INST-02]
---

## Task card
When I want dashboards, I want to install the Metrics app, so I don't set up Prometheus myself.
Card (read as is, no hints): "Install an app that shows your node's health."
Stop rule (effort clock, waits excluded): 5 minutes of effort; download wait ceiling 5 min.

## Given
- Basecamp 0.4.1, default catalog.

## Main path (intent, not UI)
1. Person finds Metrics.
2. Person installs it.
3. It appears in the sidebar.

## Extensions
2a. Unsigned: 'Install anyway'. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile | Run 2026-12-09 |
| V2 | Profile with Chat | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Under a category a person would open |  |  | UX-NAV-01 |
| installs | One confirmation | 'Install anyway' | Fails | UX-INST-01 |

## Walkthrough
- None yet.

## Evidence to capture
mx-install-01 category · -02 dialog · -03 installed.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
