---
id: j7.ol-install
journey: j7-open-link
step: ol-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-INST-01, UX-FLOW-01, UX-DOC-01]
---

## Task card
When a Load app link needs Basecamp and I don't have it, I want to download and install it from the same page, so I can get back to the app I wanted.
Card (read as is, no hints): "You clicked Load app on logos.co/basecamp but have no Basecamp. Get Basecamp onto this computer."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.
Wait clock: the download, expected 1 min, ceiling 5 min (proposed).

## Given
- A Linux computer (glibc 2.39+) with no Basecamp; the browser on logos.co/basecamp.

## Main path (intent, not UI)
1. Find the way to get Basecamp from the page.
2. Pick the file for this computer and download it.
3. Make it runnable and start it.
Postcondition: Basecamp runs, and the person knows to go back to the link.

## Extensions
3a. Linux: the AppImage doesn't run until made executable (chmod +x); the release page says so in one line (2026-12-09). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Linux x86_64, release AppImage, Install Basecamp on logos.co/basecamp | Linux 2026-12-09 (lane L) |
| V2 | macOS, Windows | not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The page's button downloads the file for this computer | It opens a release page where the person picks among files | No way to get Basecamp from the page | UX-INST-01 |
| installs | The download runs as it comes | A manual step (chmod +x) is needed | It can't be installed | UX-INST-01 |
| understandable | Something says the link needs a second click after the first launch | Nothing about the link | | UX-FLOW-01 |
| leads-on | Basecamp or the page leads back to the link | The person must remember the page | | UX-FLOW-01 |
| documented | The guide covers the download and first start | The guide is missing a step | No guide | UX-DOC-01 |

## Evidence to capture
ol-install-01 the release page · -02 the download · -03 the first start.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
