---
id: j13.lt-swap
journey: j13-lez-tokens
step: lt-swap
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-ERR-01]
---

## Task card
When there's a pool, I want to swap, so I see trading work.
Card (read as is, no hints): "Swap some of your token."
Stop rule (effort clock, waits excluded): 10 minutes of effort; confirmation waits excluded.

## Given
- A funded account (lt-start).

## Main path (intent, not UI)
1. Person fills the form.
2. Person confirms.
3. The result shows.

## Extensions
1a. Trade opens, but Connect answers 'Wallet could not be opened.'. -> fail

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
- 2026-12-09 Linux (resume): Trade (Sell/Buy, Select token) opens; no wallet, no pool, so no swap.

## Evidence to capture
lt-swap-01 form · -02 result.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
- v1 2026-12-09: grounded by the wave 2 lane H resume on Linux (same profile as lane A), 18:40 to 18:55.
