---
id: j11.kc-sign
journey: j11-keycard-signer
step: kc-sign
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01, UX-ERR-01, UX-FLOW-01]
---

## Task card
When an app wants to send from my card's account, I want to see what it asks and approve it with the PIN, so nothing goes out without me.
Card (read as is, no hints): "Send a small amount of test ETH from your Keycard account, approving it on the card."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- kc-unlock done. The Ethereum Wallet and Ethereum RPC installed, Sepolia in scope with a working endpoint.
- The card's account holds test ETH on Sepolia (calendar: a funding request, then a wait).

## Main path (intent, not UI)
1. Person starts a send in the Ethereum Wallet from the card's account.
2. The Signer shows the request: what, from which account, on which network.
3. Person approves with the card's PIN; the card signs.
4. The wallet shows the send in Activity.
Postcondition: a Sepolia transaction from the card's address, visible on an explorer.

## Extensions
1a. The account holds 0 ETH: the wallet says "insufficient funds" and keeps Send disabled; no request reaches the Signer. -> calendar wait for funds
1b. The default Sepolia endpoint doesn't answer on this network (DNS): Ethereum RPC, set another endpoint, Test. -> 1
3a. The card is not in the reader when approving: not run.
3b. Wrong PIN at approval: not run.

## Wait clock
Expected wait under 30 s from approval to "sent"; confirmation within 1 min on Sepolia; ceiling 5 min (proposed).
Calendar: funding the account (a person sends test ETH).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | ETH send on Sepolia, card in the reader | Not run yet (waiting for funds, 2026-12-09) |
| V2 | Bitcoin send on signet from a card account | Not run |
| V3 | Approve after the card was re-inserted | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The request appears in the Signer without the person going looking | The person must open the Signer themselves | The request never shows | UX-FLOW-01 |
| installs | The sending app installs with what it needs | Separate installs (Ethereum RPC) the person must find | Can't install | UX-INST-02 |
| works | The card signs and the send lands | Needs a retry | Not signed or not sent | UX-FLOW-01 |
| understandable | The request says what, how much, from where, on which network, in plain words | Raw ids or units | The person can't tell what they approve | UX-WORD-01 |
| documented | A guide covers signing with Keycard | No guide | Guide wrong | UX-DOC-01 |
| leads-on | Activity shows the send and a link to see it | The person has to look elsewhere | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they start from the Ethereum Wallet? (yes)
- Q2 Will they notice the Signer request? (findable)
- Q3 Will they understand what they approve? (understandable)
- Q4 Will they see it was sent? (leads-on)

## Evidence to capture
kc-sign-01 send form · -02 Signer request · -03 PIN prompt (no digits) · -04 Activity · tx hash.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac); main path not run yet (waiting for test funds).
