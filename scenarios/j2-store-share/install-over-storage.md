---
id: j2.install-over-storage
journey: j2-store-share
step: install-over-storage
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-INST-01]
---

## Task card
When Storage runs, I want apps to come over it.
Card (read as is, no hints): "Update the Blockchain app."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), home network behind a router.
- Storage running; an update available.

## Main path (intent, not UI)
1. Person updates an app in Applications.
2. It downloads over Storage.
Postcondition: The app is updated.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Blockchain 0.4.1 to 0.4.2 | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: download (expected 30 s, ceiling 5 min; about 80 s seen).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Comes over Storage | Falls back to GitHub | Fails | UX-INST-01 |

## Walkthrough
- Q1 Can they tell where it came from? (understandable)

## Platform notes
'Finding peers...' on the tile while it downloads.

## Evidence to capture
[downloading](../../evidence/2026-12-09/j4-macos/j4-mac-05-upgrade-downloading-not-signed.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
