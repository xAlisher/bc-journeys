---
id: j12.sw-install
journey: j12-swap-ethereum
step: sw-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install an app to swap ETH for another token."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person looks for a swap app in Applications.
2. Installs Uniswap.
3. Opens it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| findable | Uniswap is listed under Wallet; the Amm category, where a swap app would be looked for, holds only the Logos DEX App. |

## Walkthrough
- 2026-12-09 Linux: Uniswap 0.2.0 installed in 41 s and opened on 'SEPOLIA (TESTNET)', following the scope set in Ethereum RPC in j10. Token Lists 0.2.0 was installed separately.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
