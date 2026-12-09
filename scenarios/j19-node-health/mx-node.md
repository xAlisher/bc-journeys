---
id: j19.mx-node
journey: j19-node-health
step: mx-node
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-STAT-01, UX-ERR-01]
---

## Task card
When I want to watch my node, I want it running first, so there is something to watch.
Card (read as is, no hints): "Make sure your node is running."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Given
- Basecamp 0.4.1; Chat (with Delivery) installed, or the Blockchain app.

## Main path (intent, not UI)
1. Person starts or confirms the node.
2. The app shows it running.

## Extensions
2a. The Blockchain node can't bind its port (another node on the computer): it crashes and the app keeps 'retrying'. -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Delivery via Chat | Run 2026-12-09 |
| V2 | Blockchain Quick start beside another node | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The node runs |  | It crashes |  |
| understandable | A failure says why | A retry loop with no reason |  | UX-ERR-01, UX-STAT-01 |

## Walkthrough
- Q1 Will they tell 'retrying' from 'crashed'? (understandable)

## Evidence to capture
mx-node-01 running state · -02 any failure state.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
