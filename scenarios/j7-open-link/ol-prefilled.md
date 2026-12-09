---
id: j7.ol-prefilled
journey: j7-open-link
step: ol-prefilled
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-ERR-01, UX-FLOW-01]
---

## Task card
When I click a donate or pay link, I want the wallet to open with the amount and recipient filled in, so I only check and confirm.
Card (read as is, no hints): "Donate 0.001 SepoliaETH with the link on this page."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.
Wait clock: the catalog load on a cold start, expected 10 s, ceiling 60 s (proposed).

## Given
- Basecamp 0.4.1 running with the Ethereum Wallet, Keystore and Signer installed; a Sepolia account unlocked and funded (testnet only).
- A link basecamp://intent/evm.transactions.send?p=<base64url JSON: chainId, purpose, calls[{to, value, label}]>.

## Main path (intent, not UI)
1. Click the link.
2. See the wallet with the request filled in.
Postcondition: the wallet's review shows network, recipient, amount and purpose.

## Extensions
1a. 0.4.1: the link is refused (not_declared): no catalog app marks an intent "web": true, and nothing shows on screen (Linux 2026-12-09). -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Ethereum Wallet, Sepolia, Basecamp running | Linux 2026-12-09 (lane L) |
| V2 | LEZ Wallet payment link | not run: no LEZ wallet intent exists (logos-execution-zone-wallet-ui#62) |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | An installed app accepts the request from a link | | No app accepts it | UX-FLOW-01 |
| works | The app opens with the request filled in | Opens, but empty | Refused | UX-FLOW-01 |
| understandable | A refusal says what and why | | Nothing is shown | UX-ERR-01 |

## Evidence to capture
ol-prefilled-01 the screen after the click · the run log line for the link.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
