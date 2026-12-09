---
id: j10.eth-balances
journey: j10-send-ethereum
step: eth-balances
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "See how much ETH you have on the test network."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Main path (intent, not UI)
1. Person opens the wallet with an account.
2. Picks the network to look at.
3. Reads the balance.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| works | 0.5 SepoliaETH sent to the account kept showing 0 until Basecamp was restarted; the wallet has no refresh. |
| understandable | A failed network shows a raw error: 'tcp connect error: Connection refused (os error 111)'. |
| leads-on | 'Change network settings' asks to install eth_rpc_ui (a raw id), then lands in Applications, not back where it started. |

## Walkthrough
- 2026-12-09 Linux: Badge MAINNETS by default. Ethereum RPC lists Hoodi (560048) and Sepolia (11155111) as test networks; Scope set to Testnets. Deviation: this network's DNS blocked the default Sepolia endpoint, which caused the error; the wording is judged, not the blocked connection. Receive shows QR, full address and copy, but not which network it is on. Funded at about 18:35 with 0.5 SepoliaETH (on-chain balance checked): the wallet and Uniswap both showed 0 until a restart, then 0.5.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
