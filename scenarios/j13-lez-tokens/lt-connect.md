---
id: j13.lt-connect
journey: j13-lez-tokens
step: lt-connect
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-ERR-01, UX-STAT-01]
---

## Task card
When the apps are installed, I want both to use my LEZ wallet, so my tokens are in one place.
Card (read as is, no hints): "Connect the DEX and Token apps to your wallet."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Given
- lt-install done; a test password in a 600 file; the recovery phrase is never captured.

## Main path (intent, not UI)
1. Person presses Connect in each app.
2. Both show the same account.

## Extensions
1a. No wallet yet: Create wallet, password, back up the phrase. -> rejoin 2
2a. Token's Create wallet fails while the DEX holds it open: 2a1 restart Basecamp. -> rejoin 2

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | DEX first, then Token | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Both apps reach the account | Only after a restart | Not at all |  |
| understandable | A failure says why | 'could not be created' |  | UX-ERR-01 |

## Walkthrough
- None yet.

## Evidence to capture
lt-connect-01 each Connect · -02 account shown (no phrase).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
