---
id: j2.upload-share
journey: j2-store-share
step: upload-share
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-STAT-01, UX-ERR-01, UX-ERR-02, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I have a file to pass on, I want to put it on my Storage node and give someone its address, so they can fetch it in their own Basecamp.
Card (read as is, no hints): "Storage is running. Share a file with a friend who also has Basecamp."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.
Wait clock: the file's details on the other Basecamp, expected 10 s, ceiling 1 min (proposed); a 5 MB file, expected 30 s, ceiling 5 min (proposed).

## Given
- storage-start's postcondition on the sharer's Basecamp. A second Basecamp with Storage running, on another computer.

## Main path (intent, not UI)
1. Sharer uploads a file and copies its address.
2. The friend pastes the address and fetches the file's details.
3. The friend downloads the file.
Postcondition: the friend's Downloads folder holds the same file.

## Extensions
2a. The sharer's node is Not reachable (behind a router or a VM's NAT): "Fetching..." for about 6 minutes, then "Failed to fetch manifest ... after 10 attempts: Key doesn't exist" (Windows sharer, 2026-12-09). -> end
3a. Only a relay joins the two: nothing over about 64 KB arrives, "Looking for peers..." at 0 bytes (Linux, 2026-12-08). -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Sharer directly reachable | Linux 2026-12-08 |
| V2 | Sharer behind a home router | Linux 2026-12-08 |
| V3 | Sharer in a VM behind its NAT and a home router (Windows) | Windows 2026-12-09 |
| V4 | Fetching a file a well-connected node serves (a catalog CID) | Windows 2026-12-09 |
| V5 | Private fetch | Linux 2026-12-08 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must (not run) |
| V2 | must | must | must (not run) |
| V3 | n/a | n/a | rotate |
| V4 | rotate | rotate | rotate |
| V5 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Upload and the address's copy button are on Storage's screen | | | UX-FLOW-01 |
| installs | Nothing more to install | A warning or an extra install on the way | | UX-INST-01 |
| works | The friend gets the file within the ceilings | Only some networks work, or past the ceiling | It never arrives on any network | UX-STAT-01 |
| understandable | A failed fetch says why and what to do | "Key doesn't exist", or "Looking for peers..." forever | Nothing says it failed | UX-ERR-01, UX-ERR-02 |
| documented | The docs' sharing promise holds | The docs (or the app's help) say it works where it doesn't | | UX-DOC-01 |
| leads-on | The friend can open the file | | | UX-FLOW-01 |

## Platform notes
- windows: the sharer test ran from a VM behind QEMU's NAT and a home router; a directly reachable Windows sharer was not run.

## Evidence to capture
upload-share-01 the uploaded file with its address · -02 the friend's fetch while waiting · -03 its end state, with the time.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E). Wait thresholds are proposed.
