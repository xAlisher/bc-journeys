---
id: j11.kc-add
journey: j11-keycard-signer
step: kc-add
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01, UX-ERR-01, UX-FLOW-01]
---

## Task card
When my card holds keys, I want its accounts in Basecamp, so apps can use them.
Card (read as is, no hints): "Add an Ethereum account from your Keycard so apps can see it."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- kc-ready done: keys on the card, Basecamp paired, card in the reader.

## Main path (intent, not UI)
1. Person starts Add accounts on the card's wallet.
2. Person picks the account type (Ethereum or Bitcoin) and enters the PIN once.
3. Person picks one or more accounts and names them.
Postcondition: the accounts are listed under the wallet in Keycard and in the Signer; the wallet is enrolled with the signer manager.

## Extensions
2a. Wrong PIN: "Add accounts: wrong PIN: 2 tries left"; the dots stay filled and must be deleted by hand. -> retry 2
2b. The card is pulled out at the PIN step, before Show accounts: not run yet (2026-12-09: nobody at the Mac to pull it).
2c. The card is put back and the step retried: not run yet.
3a. Forget the wallet (trash icon): "Nothing on the Keycard or Shell is erased"; it leaves Keycard and the Signer and the card shows as "Unknown wallet" again. -> 1

## Wait clock
Expected wait under 5 s to list accounts and to add them; ceiling 30 s (proposed).

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | One Ethereum account, index 0, named | macOS run 2026-12-09 |
| V2 | One wrong PIN first | macOS run 2026-12-09 |
| V3 | Card pulled out mid-step | Not run (2026-12-09: no one at the Mac) |
| V4 | Bitcoin account | Not run |
| V5 | Signer app never opened before | macOS run 2026-12-09 (enrolled without it) |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | must | must |
| V3 | rotate | rotate | rotate |
| V4 | rotate | rotate | rotate |
| V5 | must | must | must |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Add accounts is the main action on the wallet | Hidden in a menu | Missing | UX-FLOW-01 |
| installs | n/a | n/a | n/a | |
| works | Accounts appear in Keycard and the Signer | Need a restart or a second Add | Not added | UX-FLOW-01 |
| understandable | Plain words; wrong PIN says tries left | Derivation paths and "First index" shown to a non-technical person without explanation | Wrong PIN without a count | UX-WORD-01, UX-ERR-01 |
| documented | A guide covers adding accounts | No guide | Guide wrong | UX-DOC-01 |
| leads-on | The done screen says where to use them next | "Apps can now use them" without naming one | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they press Add accounts on the card's wallet? (yes, the main button)
- Q2 Will they know what "First index" and m/44'/60'/0'/0 mean, or that they can ignore them? (understandable)
- Q3 Will they link "Only public keys leave the card" to their safety? (understandable)
- Q4 Will they see the accounts were added? (listed under the wallet; wallet renamed from "Unknown wallet")

## Evidence to capture
kc-add-01 type and index · -02 PIN (no digits) · -03 wrong PIN message · -04 select · -05 name · -06 done · -07 wallet list.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
