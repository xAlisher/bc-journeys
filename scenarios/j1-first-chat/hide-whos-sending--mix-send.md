---
id: j1.mix-send
journey: j1-first-chat
step: mix-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01]
---

## Task card
When mix Chat is ready, I want to send a message that hides its sender, so I can talk without being traced.
Card (read as is, no hints): "Send a private message to your friend over the mix network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Given
- mix-pool done on two instances.

## Main path (intent, not UI)
1. Person sends.
2. The other instance receives it.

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
| works | It arrives |  |  |  |
| understandable | It says it went over the mix network |  |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
mix-send-01 both sides.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
