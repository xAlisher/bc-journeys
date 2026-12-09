---
id: j1.mix-pool
journey: j1-first-chat
step: mix-pool
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01]
---

## Task card
When mix Chat starts, I want to know when it has found enough mix nodes, so I know it's safe to send.
Card (read as is, no hints): "Wait until Chat is ready to send privately."
Stop rule (effort clock, waits excluded): Wait ceiling 10 min.

## Given
- mix-start done.

## Main path (intent, not UI)
1. Person watches the status.
2. It says it's ready.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Docs page as written | Not reached 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| understandable | The pool size or a ready state is shown | Only in a log |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
mix-pool-01 status.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
