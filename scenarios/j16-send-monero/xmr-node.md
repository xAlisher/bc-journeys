---
id: j16.xmr-node
journey: j16-send-monero
step: xmr-node
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
When I want my Monero wallet to use my own computer, I want to run my own Monero node, so I don't depend on someone else's.
Card (read as is, no hints): "Run your own Monero node on this computer, on the test network."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- Basecamp 0.4.1, fresh profile, official catalog loaded (Windows: the two roots fetched first).
- At least 20 GB free on the data disk (stagenet unpruned by default; proposed).

## Main path (intent, not UI)
1. Person finds and installs the Monero node app.
2. Opens it and starts the node on the test network.
3. Waits while it syncs, seeing how far it is.
Postcondition: the node runs, synced to the stagenet tip.

## Extensions
3a. The sync takes hours: calendar wait, `status: waiting` with `resume_after`. -> rejoin 3 in a later session

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, defaults (stagenet, not pruned) | Runs 2026-12-09, macOS and Windows |
| V2 | "Prune the blockchain" ticked | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | In Applications under a plain name | Only search or the guide | Not offered | UX-FLOW-01 |
| installs | Install plus the unsigned confirmation | Extra steps | Fails | |
| works | First block within 2 minutes; at the tip within the ceiling: stagenet 6 hours (proposed) | At the tip past the ceiling | Never syncs | |
| understandable | Height x / y and a percentage shown; settings say what their defaults mean | Raw values (-1) with no explanation; no hint of how long | Nothing shows progress | UX-WORD-01 |
| documented | A guide covers it with disk and time | | | |
| leads-on | The wallet can use it (xmr-node-pick) | | | UX-FLOW-01 |

## Walkthrough
- 2026-12-09 macOS: Applications › Monero Node › Install › Install anyway, under a minute. Opens STOPPED on stagenet; settings show Peers out/in and Rate up/down as -1 and "Prune the blockchain" unticked. Start: height 1,461 within 45 s; 5.4% (height 123,230 of 2,268,326) at 15 min.
- 2026-12-09 Windows: same; height 181 within 38 s, 3.3% at 21 min.
- 2026-12-10 Linux: same app and defaults; installed in about 15 s. Start: 'Height 1 · Waiting for peers · 0 out · 0 in' for 15 minutes, Restart included; the node log showed every seed peer dropping the handshake (another stagenet node on the same connection was synced, so possibly the network). Not judged.
- 2026-12-11 Windows: at the tip (2,268,751) about 13 h 20 min after Start, past the proposed 6 h ceiling. After Windows update restarts closed Basecamp, the node reopened STOPPED and needed Start; then 'Synchronized' within 56 s.

## Change log
- v1 2026-12-09: stub from the 2026-12-09 Linux run (wave 1, lane F); the step was not run.
- v2 2026-12-09: drafted from the own-node runs (wave 3, lane N).
- v2 2026-12-10: Linux walkthrough added (wave 4, lane O); no change to the expectations.
- v2 2026-12-11: Windows walkthrough added (lane N2); no change to the expectations.
