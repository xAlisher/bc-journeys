---
id: j15.btc-node-pick
journey: j15-send-bitcoin
step: btc-node-pick
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When my own node runs, I want the wallet to use it, so my balance comes from my own computer.
Card (read as is, no hints): "Make the Bitcoin wallet use your own node."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- btc-node done or running on the same network (signet); Bitcoin Wallet installed.
- For works: a Bitcoin test account in Keystore (restored test wallet, index 0, Test networks ticked).

## Main path (intent, not UI)
1. Person opens the wallet's network or node settings.
2. Picks their own node, the one running in Logos, on the same network.
3. Saves; the wallet reads balance and history from the node once it is synced.

## Extensions
3a. Node still syncing: the wallet says so ("Your node is syncing. Block x of y. The balance catches up once it is synced.") with Open Bitcoin Node. -> wait, rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Node in Logos, picked while it syncs, restored funded account | Run 2026-12-09 macOS |
| V2 | Node at an address | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The node choice is in the wallet's network or node dialog | Only reached through a dialog named for another network, or the guide | No way to pick it | UX-FLOW-01 |
| installs | Nothing to install beyond the wallet | | | |
| works | After the node syncs the wallet shows the account's known balance, read from the node | Needs a restart or a second save | Wallet never reads from the node | |
| understandable | The choice shows the node's state; while it syncs the wallet says so | Contradictory wording | Wallet silent while waiting | UX-WORD-01 |
| documented | A guide covers picking your own node | | | |
| leads-on | Balance and send follow | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-09 macOS: Wallet opens on MAINNET; badge › "Connect to mainnet" › Customise › signet › Your own node (MOST PRIVATE) › In Logos, showing "Open Bitcoin Node… 50%". Saved. With the account opened, Balance said "Your node is syncing. Block 265,871 of 334,492 (84%). The balance catches up once it is synced." and the badge "SIGNET · 84%".
- 2026-12-09 Windows: same dialog and choice; saved while the node was at about 0.7%.
- 2026-12-10 Linux: same dialog and wording ('Your node is syncing. Block 230,864 of 334,594 (34%)'). After the node synced: headers, then 'Syncing 100% ... from your node', then 'Synced', Activity empty until Refresh, then all transactions within 60 s.

## Change log
- v1 2026-12-09: stub from the 2026-12-09 Linux run (wave 1, lane F); the step was not run.
- v2 2026-12-09: drafted from the own-node runs (wave 3, lane N).
- v2 2026-12-10: Linux walkthrough added (wave 4, lane O).
