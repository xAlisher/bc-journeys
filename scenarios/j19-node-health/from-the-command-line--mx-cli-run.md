---
id: j19.mx-cli-run
journey: j19-node-health
step: mx-cli-run
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
rules: [UX-DOC-01]
---

## Task card
When I run nodes without a desktop, I want to start one from the command line, so I can watch it the same way.
Card (read as is, no hints): "Run a Logos node from the command line, following docs.logos.co."
Stop rule (effort clock, waits excluded): 60 minutes of effort; sync excluded.

## Given
- A Linux server with root and a public IPv4 (a normal user with its own HOME also works; move the ports if another node holds them).

## Main path (intent, not UI)
1. Person follows the run-a-node guide.
2. The node syncs.

## Extensions
- 1a. No root: run as a normal user with HOME set to the node folder; everything else is the same.
- 1b. Ports held by another node on the computer: set network.backend.swarm.port, api.backend.listen_address and the Delivery ports.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Guide as written | Linux 2026-12-09 (lane L, as a normal user, ports moved) |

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
- 2026-12-09 Linux: steps 3 to 8 as written with logosctl 0.4.0; the three modules installed by root hash, started at the first try, and the Blockchain module synced in minutes.

## Evidence to capture
mx-cli-run-01 terminal output (text).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
- v1 2026-12-09: first Linux run (wave 3, lane L); extensions 1a, 1b.
