---
id: j10.eth-send
journey: j10-send-ethereum
step: eth-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Send 0.01 test ETH to this address: 0x905aedd6a5E2249Ce4cD70dFa5F975F582d5EDbe."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person opens Send.
2. Picks the network, enters the recipient and amount.
3. Picks a fee speed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | Send picks Hoodi first, where the account has nothing; the funded Sepolia has to be chosen by hand. |

## Walkthrough
- 2026-12-09 Linux: Network, token with balance (ETH 0.5), recipient, amount, then Low, Market or Fast. Fee shown as 'at most <0.00001 ETH'; gas limit 207,391 for a plain transfer. 0.01 ETH sent to the atomic swap app's key (j14).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
