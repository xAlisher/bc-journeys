---
id: j14.as-setup
journey: j14-atomic-swap
step: as-setup
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Get the swap app ready to trade."
Stop rule (effort clock, waits excluded): 15 minutes of effort; activation on the wait clock (the app says a minute or more).

## Main path (intent, not UI)
1. Person creates the Ethereum key.
2. Creates a LEZ account.
3. Activates the LEZ account.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| works | 'Activate account' fails twice: 'get_account failed: Parse error: invalid type: null, expected struct Account'. |
| understandable | Advanced settings shows the swap's private key in a plain text field; the docs say you never see it. |
| documented | The docs ask for about 0.01 Sepolia ETH; the app says 'a few hundredths is plenty'. |
| leads-on | With the LEZ account not activated, the swap can't go on to trading. |

## Walkthrough
- 2026-12-09 Linux: Opens on Setup, as the docs say. 'Generate a key' gives the app's own Ethereum key 0x905aedd6a5E2249Ce4cD70dFa5F975F582d5EDbe, separate from the Keystore. A LEZ account was created. Activation failed at 16:29 and 16:32 while the LEZ testnet endpoint answered. To retry once funded. Draft filing kept with the run. A third try at 18:45, after a restart and with the key funded, failed the same way.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
