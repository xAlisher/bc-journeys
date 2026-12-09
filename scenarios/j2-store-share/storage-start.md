---
id: j2.storage-start
journey: j2-store-share
step: storage-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-INST-01, UX-WORD-01]
---

## Task card
When I install Storage, I want it running without decisions I can't make.
Card (read as is, no hints): "Install Storage and get it running."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), home network behind a router.

## Main path (intent, not UI)
1. Person installs Storage.
2. Picks Guided setup, keeps the defaults.
3. The node starts.
Postcondition: Storage shows peers.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Main profile | 2026-12-09 run |
| V2 | Fresh profile | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |
| V2 | rotate |

## Expectations per check
Waits: start (expected 20 s, ceiling 2 min).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Signed, nothing else changes | Signer-change warning |  | UX-INST-01 |
| understandable | Each setup choice is explained | A default that surprises |  | UX-WORD-01 |

## Walkthrough
- Q1 Will they accept the home folder as Downloads? (understandable)

## Platform notes
Downloads folder defaults to the home folder.

## Evidence to capture
[gate](../../evidence/2026-12-09/j2-macos/j2-mac-01-storage-install-gate.png) · [folder](../../evidence/2026-12-09/j2-macos/j2-mac-02-downloads-folder-default.png) · [started](../../evidence/2026-12-09/j2-macos/j2-mac-03-storage-started.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
