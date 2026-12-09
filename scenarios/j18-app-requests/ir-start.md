---
id: j18.ir-start
journey: j18-app-requests
step: ir-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When I bridge to LEZ, I want the Blockchain app to ask my LEZ Wallet for the account, so I don't type it.
Card (read as is, no hints): "Move tokens from your Blockchain wallet to your LEZ account."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Given
- Blockchain and LEZ Wallet from the catalog.

## Main path (intent, not UI)
1. Person starts the bridge.
2. Basecamp asks which app answers.

## Extensions
1a. The catalog's Blockchain has only Channel Deposit with typed-in metadata. -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Catalog apps | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | An action that asks another app exists |  | None in the catalog | UX-FLOW-01 |
| works | The request reaches the chooser |  | No request |  |

## Walkthrough
- None yet.

## Evidence to capture
ir-start-01 wallet tab · -02 deposit form.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
