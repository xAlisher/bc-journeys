---
id: j13.lt-position
journey: j13-lez-tokens
step: lt-position
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-ERR-01]
---

## Task card
When I've provided liquidity, I want to see and withdraw it.
Card (read as is, no hints): "Take your liquidity out."
Stop rule (effort clock, waits excluded): 10 minutes of effort; confirmation waits excluded.

## Given
- A funded account (lt-start).

## Main path (intent, not UI)
1. Person fills the form.
2. Person confirms.
3. The result shows.

## Extensions
1a. Pool › View positions says 'Connect a wallet to see your liquidity positions.', and Connect fails. -> fail

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Funded public account | Paused 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | It goes through |  |  |  |
| understandable | Fees and states are shown |  |  | UX-STAT-01 |

## Walkthrough
- 2026-12-09 Linux (resume): Pool › View positions reachable; empty until a wallet connects, which fails.

## Evidence to capture
lt-position-01 form · -02 result.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
- v1 2026-12-09: grounded by the wave 2 lane H resume on Linux (same profile as lane A), 18:40 to 18:55.
