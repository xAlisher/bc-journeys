---
id: j4.run-node
journey: j4-mine-bridge
step: run-node
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-INST-01, UX-STAT-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When Basecamp is running, I want a node of my own online, so it can earn tokens for me.
Card (read as is, no hints): "Get a Logos Blockchain node running in Basecamp and show it's online."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- j0's postcondition: Basecamp 0.4.1 on the home screen. Network on.
- V1: the Blockchain app not installed. V2: installed, with a synced node from an earlier session.

## Main path (intent, not UI)
1. Person finds and installs the Blockchain app from the catalog.
2. Person opens it and sets up a node (Quick start on a fresh profile).
3. Person starts the node and waits until it says Online.
Postcondition: the Node tab reads Online and the stage track ticks Started and Online.

## Extensions
2a. A node from an earlier session exists: no setup, Start Node. -> rejoin 3 (2026-12-09)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, Quick start | 2026-12-02 on 0.4.0; not re-run on 0.4.1 |
| V2 | Profile carried over from 0.4.0, node data synced | 2026-12-09 run |
| V3 | Advanced setup | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |
| V3 | rotate | rotate |

## Expectations per check
Waits: install (expected 30 s, ceiling 3 min); Online from a synced node (expected 30 s, ceiling 5 min);
first sync from scratch (expected hours: a calendar wait, checkpoint it) (proposed).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The Blockchain app shows in the catalog under a category a newcomer would look in | Only found by searching its package name | Not in the default catalog | UX-INST-01 |
| installs | Installs from the default catalog, signed, no other changes | An untrusted-publisher warning, or an install that stops something running | It won't install | UX-INST-01 |
| works | The node reaches Online within the ceiling | Past the ceiling | Never Online | UX-STAT-01 |
| understandable | States and buttons say what they do (Start Node, Online, the stage track) | A label that hides its action (Fund for mining) | | UX-WORD-01 |
| documented | The run-a-node guide matches the app | Out of date in places | Its steps fail | UX-DOC-01 |
| leads-on | Mining or earning is one tab away | | Nothing points on | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look for a node app after hearing a node earns tokens? (j0 leads-on)
- Q2 Will they find Blockchain in the catalog? (findable)
- Q3 Will they read Start Node and Fund as they are meant? (understandable)
- Q4 Will they see it's online? (understandable, leads-on)

## Evidence to capture
run-node-01 the catalog entry and install dialog · -02 the Node tab while starting, with time · -03 Online.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 run (V2) and the 2026-12-02 run (V1, on 0.4.0).
