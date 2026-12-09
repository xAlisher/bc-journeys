---
id: j10.eth-rpc-verified
journey: j10-send-ethereum
step: eth-rpc-verified
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When I don't want to trust a single RPC provider, I want the wallet's reads checked, so a wrong balance can't fool me.
Card (read as is, no hints): "Have what your Ethereum wallet reads checked by the verified proxy instead of trusted."
Stop rule (effort clock, waits excluded): 20 minutes of effort; light-client sync up to 10 minutes counts as a wait.

## Given
- Ethereum Wallet and Ethereum RPC installed, a wallet unlocked, a network enabled.

## Main path (intent, not UI)
1. Person turns on verified routing for the chain in Ethereum RPC.
2. Person sets up and starts the verified proxy.
3. The proxy follows the chain and answers verified calls.
4. The wallet shows balances read through it.

## Extensions
- 2a. The proxy app isn't installed: Open Verified Proxy offers to install it.
- 3a. The proxy stays NOT TRACKING ("light client doesn't know the current and next sync committees"): block.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Sepolia wallet, proxy defaults (mainnet) | Linux 2026-12-09 (lane L) |

## Expectations per check
Checks not listed follow the journey defaults.

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | A verified call answers within the wait |  | The proxy never tracks | UX-FLOW-01 |
| understandable | The app says which chain is verified and what it waits for | Chain or wait unclear |  | UX-WORD-01 |

## Walkthrough
- 2026-12-09 Linux: switch on for Sepolia, install offered, defaults started on mainnet, RUNNING then NOT TRACKING for 5+ minutes; every call refused.

## Evidence to capture
eth-rpc-verified-01 Sepolia warning, -02 install offer, -03 running, -04 not tracking.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
- v1 2026-12-09: task card, path and expectations from the Linux run (wave 3, lane L).
