---
id: j19.mx-cli-scrape
journey: j19-node-health
step: mx-cli-scrape
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-DOC-01]
---

## Task card
When I run nodes without a desktop, I want to watch them with my own tools, so I can spot trouble early.
Card (read as is, no hints): "Have your own Prometheus scrape the node's metrics endpoint, following docs.logos.co."
Stop rule (effort clock, waits excluded): 30 minutes of effort.

## Given
- The node's metrics endpoint from Serve its metrics on one endpoint.
- A Prometheus server that can reach it.

## Main path (intent, not UI)
1. Person adds a scrape job for the node.
2. Person reloads Prometheus.
3. Person checks the target is up and queries series by module.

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
| documented | The guide gives the scrape job to paste | The job has to be written by hand |  | UX-DOC-01 |

## Walkthrough
- 2026-12-09 Linux: the guide's prometheus.yml block is empty; a hand-written job (job_name logos-node) gave up 1 and series from all three modules.

## Evidence to capture
mx-cli-scrape-03 config and query output (text).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 3, lane L).
