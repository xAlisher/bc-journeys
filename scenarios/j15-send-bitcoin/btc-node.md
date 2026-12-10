---
id: j15.btc-node
journey: j15-send-bitcoin
step: btc-node
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When I want my Bitcoin wallet to read the chain from my own computer, I want to run my own node, so no one else learns which blocks I fetch.
Card (read as is, no hints): "Run your own Bitcoin node on this computer, on the test network."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- Basecamp 0.4.1 with a fresh profile and the official catalog loaded (Windows: the catalog's two roots fetched first, see j0).
- At least 5 GB free on the data disk (signet with the default prune keeps about 550 MB; proposed).

## Main path (intent, not UI)
1. Person finds an app that runs a Bitcoin node and installs it.
2. Person opens it and starts the node on the test network.
3. Person waits while it syncs, seeing how far it is.
Postcondition: the node runs, synced to the network tip, and stays running.

## Extensions
2a. The app opens on signet already (default in 0.4.1); mainnet and testnet4 are in the Network menu. -> rejoin 2
3a. The sync outlasts the session: calendar wait, `status: waiting` with `resume_after`. -> rejoin 3 in a later session

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, defaults (signet, prune 550 MiB, optional package left ticked) | Runs 2026-12-09, macOS and Windows |
| V2 | Mainnet | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The node app is in Applications under a plain name | Only a search or the guide finds it | Not offered on this system | UX-FLOW-01 |
| installs | Install plus the one unsigned-package confirmation | Extra steps or a retry | Install fails | UX-FLOW-01 |
| works | Start works, the first block arrives within 2 minutes, and the node reaches the tip within the ceiling: signet 60 minutes (proposed) | Reaches the tip, but past the ceiling | Never syncs, or stops | |
| understandable | Status, block x of y and a percentage are shown while it syncs | Progress missing or contradictory; raw settings without explanation | Nothing says whether it is doing anything | UX-WORD-01 |
| documented | A guide says how to run the node in Basecamp and what it costs in disk and time | | | |
| leads-on | The wallet can be pointed at it (btc-node-pick) | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-09 macOS (m1): Applications › Bitcoin Node (Details: "Run and manage a local Bitcoin node (Bitcoin Core)") › Install › "Install anyway" (unsigned): installed in under a minute. The app opens STOPPED on signet with prune 550 MiB. Start: 4 peers and block 2,231 within 30 s; 61.5% at 14.5 min; 98.3% at 35 min. Status line "Block x of y", "Syncing n%", peers, uptime, pruned-below, on-disk.
- 2026-12-09 Windows (VM, 4 vCPU): same path; block 1,107 within 38 s, then about 1.7k blocks a minute (0.7% at 24 min) with the Monero node syncing alongside.
- 2026-12-10 Linux: same path; installed in about 40 s; Start: 4 peers within 22 s, 19% at 8 min, 'Synchronized' at block 334,597 after 45 min. At the tip 'On disk 207 MB', while the data folder held about 5.2 GB (chainstate 4.6 GB): the Given's 5 GB is about the real need.

## Change log
- v1 2026-12-09: stub from the 2026-12-09 Linux run (wave 1, lane F); the step was not run.
- v2 2026-12-09: drafted from the own-node runs on macOS and Windows (wave 3, lane N).
- v2 2026-12-10: Linux walkthrough added (wave 4, lane O).
