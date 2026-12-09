---
id: j13.lt-start
journey: j13-lez-tokens
step: lt-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When I want to try tokens on LEZ, I want tokens in my LEZ account, so I can pay fees.
Card (read as is, no hints): "Get some testnet tokens into your LEZ account."
Stop rule (effort clock, waits excluded): 15 minutes of effort; LEZ finality (about 10 h) on the calendar clock.

## Given
- A LEZ account (from the DEX App's wallet or the LEZ Wallet), empty.

## Main path (intent, not UI)
1. Person finds how to get testnet tokens.
2. Tokens arrive in the account.

## Extensions
1a. The LEZ Faucet app (separate repository): installs, but fails to load ('Timeout waiting for ui-host'). -> rejoin 1
1b. Tokens from someone else's wallet (run: a request to a funded lane). -> rejoin 2
1c. The account was made by the DEX App or Token with LEZ Core 0.4.3: its address is in the old format, and tokens deposited by its key land in a different account the app can't see. -> fail

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Request from a funded wallet | Run 2026-12-09, paused |
| V2 | LEZ Faucet app | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | A faucet or the bridge is reachable from Basecamp | Only via a repository found elsewhere |  | UX-FLOW-01 |
| works | Tokens arrive |  | No way |  |

## Walkthrough
- 2026-12-09 Linux (resume): no installed app shows the account's initial key (LEZ Wallet won't load beside DEX/Token). LEZ Core 0.4.3 has no initial-key method; the account id is the pre-rotation one, so a deposit by its key would credit another id. Not funded.

## Evidence to capture
lt-start-01 empty account · -02 faucet attempt · -03 balance after.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
- v1 2026-12-09: grounded by the wave 2 lane H resume on Linux (same profile as lane A), 18:40 to 18:55.
