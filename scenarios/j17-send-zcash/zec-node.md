---
id: j17.zec-node
journey: j17-send-zcash
step: zec-node
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When I want my Zcash wallet to read the chain from my own computer, I want to run my own Zcash node, so no server learns what I look up.
Card (read as is, no hints): "Run your own Zcash node on this computer, on the test network."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- Basecamp 0.4.1 with a fresh profile and the official catalog loaded.
- Free space on the data disk for a full testnet node (Zebra keeps the whole chain; no prune setting in the app). Size not known yet: record it when the node reaches the tip.

## Main path (intent, not UI)
1. Person finds the Zcash node app and installs it.
2. Opens it and starts the node on the test network.
3. Waits while it syncs, seeing how far it is.
Postcondition: the node runs, synced to the testnet tip.

## Extensions
3a. The sync takes many hours or days: calendar wait, `status: waiting` with `resume_after`. -> rejoin 3 in a later session

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, defaults (testnet, 25 initial peers, nothing opened to other programs) | Run 2026-12-10 Linux |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | In Applications under a plain name | Only search or the guide | Not offered | UX-FLOW-01 |
| installs | Install plus the unsigned confirmation | Extra steps | Fails | |
| works | First blocks within 2 minutes; at the tip within the ceiling (proposed: 24 hours on testnet) | At the tip past the ceiling | Never syncs | |
| understandable | Height x of y, a percentage, against the real network tip | The tip or percentage is wrong, or differs from what the wallet says | Nothing shows progress | UX-WORD-01 |
| documented | A guide covers it, with disk and time | | | |
| leads-on | The wallet can use it (zec-node-pick) | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-10 Linux: Applications > Wallet > Zcash Zebra Node (last row, below the fold) > Install > Install anyway: about 30 s. Opens STOPPED on testnet. Start (15:11): 39 peers and height 7,200 within 46 s. The status line reads "Height 7,200 / 3,671,828 · Syncing · 3,664,628 blocks behind · 0.1%"; the second figure is Zebra's estimate and drifted down to 3.6M while the testnet tip was past 4,721,871. The Zcash Wallet on the same node said "4,687,521 blocks behind".

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F); not run.
- v2 2026-12-10: drafted from the own-node run on Linux (wave 4, lane O).
