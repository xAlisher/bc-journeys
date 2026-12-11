---
id: j16.xmr-node-pick
journey: j16-send-monero
step: xmr-node-pick
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When my own Monero node runs, I want the wallet to use it, so my wallet talks only to my computer.
Card (read as is, no hints): "Make the Monero wallet use your own node."
Stop rule (effort clock, waits excluded): 5 minutes or 2 dead ends without the guide.

## Given
- xmr-node running on stagenet; Monero Wallet installed.
- For works: the restored stagenet test wallet (restore height 2267500).

## Main path (intent, not UI)
1. Person opens the wallet's Node settings.
2. Picks their own node in Logos and saves.
3. The wallet syncs from the node once the node is synced, and shows the known balance.

## Extensions
3a. Node still syncing: the wallet should say so and point to the node app. -> wait, rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Node in Logos, picked while it syncs, restored funded wallet | Run 2026-12-09 macOS |
| V2 | Node at an address | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Node choice is on the wallet's first screen ("Set up Node", Node) | Only the guide | No way | UX-FLOW-01 |
| installs | Nothing extra | | | |
| works | After the node syncs the wallet shows the known balance | Needs a restart | Never syncs from the node | |
| understandable | The wallet shows the node's state, and says when it waits for the node | Progress counts to the node's partial height with no word that the node is behind | Nothing | UX-WORD-01 |
| documented | A guide covers it | | | |
| leads-on | Balance and send follow | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-09 macOS: Monero Wallet › "Set up Node for stagenet" › Open Node › Your own node (MOST PRIVATE) › In Logos: "Node on this device: running, Address: http://127.0.0.1:38081". Save; header "local node 0ms". Restored wallet: "Syncing 1 / 130531 (0%)" for minutes; nothing said the node itself was at about 6%.
- 2026-12-09 Windows: same choice and wording; saved; header "local node 351ms".
- 2026-12-10 Linux: same dialog and wording; saved. With the node at height 1 and no peers, the restored wallet showed 'Syncing 1 / 1 (100%) · local node 13ms' and 0 XMR.
- 2026-12-11 Windows: choice kept across the restart; header 'local node stopped' while the node was off. With the node synced, the restored wallet synced in about 70 s and showed the known balance and history.

## Change log
- v1 2026-12-09: stub from the 2026-12-09 Linux run (wave 1, lane F); the step was not run.
- v2 2026-12-09: drafted from the own-node runs (wave 3, lane N).
- v2 2026-12-10: Linux walkthrough added (wave 4, lane O).
- v2 2026-12-11: Windows walkthrough added (lane N2); no change to the expectations.
