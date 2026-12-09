---
id: j2.upload-share
journey: j2-store-share
step: upload-share
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
rules: [UX-STAT-01, UX-ERR-01]
---

## Task card
When I upload a file, I want a friend to download it with the code.
Card (read as is, no hints): "Upload a file and have your friend download it."
Stop rule (effort clock, waits excluded): 10 minutes (wait clock separate).

## Given
- Basecamp 0.4.1 on a Mac (Apple silicon), home network behind a router.
- A second Basecamp with Storage plays the friend.

## Main path (intent, not UI)
1. Person uploads a file and copies its CID.
2. Friend pastes the CID in Fetch Manifest.
3. Friend downloads the file.
Postcondition: The friend has the same file.

## Extensions
3a. Download stays 'Looking for peers...' at 0 bytes when both nodes are Not reachable. Seen 2026-12-09.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Both nodes on one Mac, Not reachable | 2026-12-09 run |

## Coverage matrix
|    | macOS |
|----|-------|
| V1 | must |

## Expectations per check
Waits: upload (at once); manifest (seconds); download (expected 30 s, ceiling 5 min; never started in 16 min).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The file arrives | Arrives past the ceiling | Never | UX-STAT-01 |
| understandable | A stuck download says why | Endless 'Looking for peers...' |  | UX-ERR-01 |

## Walkthrough
- Q1 Will they know why it doesn't arrive? (understandable)

## Platform notes
Same result as Linux behind a home router.

## Evidence to capture
[uploaded](../../evidence/2026-12-09/j2-macos/j2-mac-04-upload-complete-cid.png) · [manifest](../../evidence/2026-12-09/j2-macos/j2-mac-05-second-node-got-manifest.png) · [stuck](../../evidence/2026-12-09/j2-macos/j2-mac-06-second-node-looking-for-peers.png)

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 macOS run (lane D, m1, Basecamp 0.4.1).
