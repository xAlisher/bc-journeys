---
id: j10.eth-rpc-endpoint
journey: j10-send-ethereum
step: eth-rpc-endpoint
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Use a different connection for the test network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens Ethereum RPC.
2. Picks the network and enters an endpoint.
3. Tests and saves it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: The Sepolia endpoint was changed to another public Sepolia endpoint; Test answered 'Answered for chain 11155111 (route: direct)' and the wallet then showed Sepolia 0 ETH.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
