---
id: j2.storage-start
journey: j2-store-share
step: storage-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-INST-01, UX-ERR-01, UX-ERR-02, UX-STAT-01, UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I want to keep my files on my own node, I want to get Logos Storage running in Basecamp, so I can put a file on it.
Card (read as is, no hints): "Basecamp is open. Get Logos Storage running."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.
Wait clock: Storage app install, expected 20 s, ceiling 2 min (proposed). Node start after setup, expected 5 s, ceiling 1 min (proposed).

## Given
- Basecamp 0.4.1 on its home screen, a fresh profile, network on. Storage app not installed.

## Main path (intent, not UI)
1. Person finds Storage among Basecamp's apps and installs it.
2. Person opens it and goes through its first-run setup.
3. The node starts and shows that it is running and connected.
Postcondition: the Storage app shows the node running (Stop button), peers, and an Upload box.

## Extensions
1a. Windows 0.4.1: Applications says "Couldn't reach the repositories ... Check your connection" and Package Manager "Nothing available for this platform" (logos-package-downloader#61): 1a1 download the .lgx, Install Local Package, "Install anyway". -> rejoin 2
3a. The node is Not reachable (behind a router or a VM's NAT): the dot turns yellow; its help says others reach you through a relay. -> rejoin, but see upload-share 3a.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Installed from Applications (default catalog) | Linux 2026-12-08 and 2026-12-09 (second Basecamp) |
| V2 | Windows: installed from a local .lgx (catalog unreachable) | Windows 2026-12-09 |
| V3 | An older Storage folder in the home folder, profile on another disk | Linux 2026-12-08 |
| V4 | Guided vs Advanced setup | Guided run; Advanced not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must (blocked by #61) |
| V2 | n/a | n/a | rotate |
| V3 | rotate | rotate | n/a |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Storage is in Applications on a fresh Basecamp | Only a guide or a search finds it | It isn't offered on this system | UX-FLOW-01 |
| installs | Installs from Applications with at most one confirmation | Extra confirmations, or a warning about a signer change | Can't be installed from Applications | UX-INST-01 |
| works | The node runs within the ceiling after setup | Runs past the ceiling, or only after a retry | Never starts | UX-STAT-01 |
| understandable | Setup and status say what they mean in plain words | A raw path or error, an unexplained status | Fails with nothing said | UX-ERR-01, UX-ERR-02, UX-WORD-01 |
| documented | The docs match where the config lives and what setup asks | Docs differ from what shipped | The docs' steps fail | UX-DOC-01 |
| leads-on | Upload is right there once it runs | The person must look for the next action | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look for Storage under Applications? (findable)
- Q2 Will they notice how to install it? (findable, installs)
- Q3 Will they read Guided, Select Drives and the Downloads folder as theirs to set? (understandable)
- Q4 Will they see the node running and ready? (understandable, leads-on)

## Platform notes
- windows: record the catalog error, how Storage was installed, the setup's Downloads folder text, the node status and peer count.

## Evidence to capture
storage-start-01 Applications on a fresh Basecamp · -02 the install confirmation · -03 each setup screen · -04 the running node.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E). Wait thresholds are proposed.
