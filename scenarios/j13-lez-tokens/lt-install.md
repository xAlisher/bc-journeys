---
id: j13.lt-install
journey: j13-lez-tokens
step: lt-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-INST-01, UX-ERR-02]
---

## Task card
When I want to make and trade tokens, I want to install the DEX and Token apps, so I can use them with my wallet.
Card (read as is, no hints): "Install the apps for creating and trading tokens."
Stop rule (effort clock, waits excluded): 5 minutes of effort; install waits ceiling 5 min each.

## Given
- LEZ Wallet 1.4.0 (lez_core 0.8.0) installed.

## Main path (intent, not UI)
1. Person installs Logos DEX App.
2. Person installs Token.
3. All three apps open.

## Extensions
1a. The DEX App's install downgrades lez_core to 0.4.3; LEZ Wallet then won't load. -> rejoin 2

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | LEZ Wallet installed first | Run 2026-12-09 |
| V2 | No LEZ Wallet | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Installs without changing other apps | 'Install anyway' | Breaks an installed app | UX-INST-01 |
| understandable | A downgrade says what it breaks | Listed only |  | UX-ERR-02 |

## Walkthrough
- Q1 Will they notice 'lez_core 0.8.0 -> 0.4.3' in the dialog? (understandable)

## Evidence to capture
lt-install-01 each dialog · -02 LEZ Wallet after.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
