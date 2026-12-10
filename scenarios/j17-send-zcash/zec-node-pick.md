---
id: j17.zec-node-pick
journey: j17-send-zcash
step: zec-node-pick
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When my own Zcash node runs, I want the wallet to use it, so the wallet talks only to my computer.
Card (read as is, no hints): "Make the Zcash wallet use your own node."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- zec-node running on testnet; Zcash Wallet installed.
- For works: the restored test wallet (birthday height 4,718,700) with its known balance.

## Main path (intent, not UI)
1. Person opens the wallet's Node settings ("Set up Node for testnet", or Node).
2. Picks their own node in Logos and saves.
3. The wallet scans from the node once the node is synced, and shows the known balance.

## Extensions
1a. A wallet is open: the Settings tab shows the choice greyed, "Close the wallet to change them". -> close, rejoin 1
3a. Node still syncing: the wallet says so ("Your node is still syncing, N blocks behind"). -> wait, rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Node in Logos, picked while it syncs, restored funded wallet | Run 2026-12-10 Linux |
| V2 | Node at an address | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The node choice is in the wallet's Node dialog | Only the guide | No way | UX-FLOW-01 |
| installs | Nothing extra | | | |
| works | After the node syncs the wallet shows the known balance | Needs a reopen | Never scans from the node | |
| understandable | The dialog shows the node's state; while it syncs the wallet says so | Contradictory numbers or times | Nothing | UX-WORD-01 |
| documented | A guide covers it | | | |
| leads-on | Balance and send follow | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-10 Linux: Zcash Wallet > testnet > Open Node > Your own node (MOST PRIVATE) > In Logos: "Running · height 26,000 of 3,639,574 · 40 peers. Still syncing: the wallet sees the chain only as far as your node has it." Saved; restored the test wallet. Home: "Your node is still syncing, 4,687,521 blocks behind. Until it catches up, the wallet can't see newer blocks", next to "Scanning · block — of 34,400 (0%) · under a minute left". Switching to Public sources needs Close wallet first.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F); not run.
- v2 2026-12-10: drafted from the own-node run on Linux (wave 4, lane O).
