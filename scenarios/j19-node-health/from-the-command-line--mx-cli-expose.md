---
id: j19.mx-cli-expose
journey: j19-node-health
step: mx-cli-expose
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-DOC-01]
---

## Task card
When I run nodes without a desktop, I want to watch them with my own tools, so I can spot trouble early.
Card (read as is, no hints): "Serve your node's Blockchain, Storage and Delivery metrics on one endpoint, following docs.logos.co."
Stop rule (effort clock, waits excluded): 30 minutes of effort.

## Given
- A node from Run a node from the command line, its daemon running and the three modules started.

## Main path (intent, not UI)
1. Person installs and loads the openmetrics module.
2. Person checks the Blockchain module reports metrics.
3. Person writes the endpoint config and starts it.
4. Person checks /health and /metrics.
5. Person keeps the endpoint private.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Guide as written | Linux 2026-12-09 (lane L) |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| documented | The guide works as written |  |  | UX-DOC-01 |

## Walkthrough
- 2026-12-09 Linux: steps 1 to 5 as written (port 9474, as 9464 was taken); /metrics had all three modules and ended with # EOF.

## Evidence to capture
mx-cli-expose-02 terminal output (text).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 3, lane L).
