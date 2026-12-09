---
id: j0.find-download
journey: j0-install-basecamp
step: find-download
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-NAV-01, UX-WORD-01, UX-DOC-01]
---

## Task card
When a friend tells me about Basecamp, I want to find the official download for my computer, so I can try it.
Card (read as is, no hints): "A friend says you should try Basecamp, from logos.co. Find where to
download it for this computer. Stop just before the download starts."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends. This step has no guide to fall back on: hitting it is block.

## Given
- A browser with no history or cookies for logos.co; the person starts at https://logos.co.
- No Basecamp on this computer.

## Main path (intent, not UI)
1. Person opens logos.co.
2. Person follows the site's offer to get Basecamp.
3. The download for their system is one action away.
Postcondition: the person is one action from the right file for their system.

## Extensions
2a. The home page's Install button opens /basecamp, which has its own Install button (all three, 2026-12-09). -> rejoin 3
2b. macOS: every Install button opens the GitHub release page in a new tab: 2b1 the person finds the Mac file under Assets, below the release notes. -> rejoin 3
2c. The person follows the install guide (Get started, Guides) instead: it sends them to the GitHub release page. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Start at the logos.co home page | All three runs, 2026-12-09 |
| V2 | Start at logos.co/basecamp (a shared link) | The page with the per-system button |
| V3 | Start at the install guide on docs.logos.co | The guide's route goes to GitHub |
| V4 | Linux on ARM (aarch64) | The button serves the aarch64 AppImage there |
| V5 | An Intel Mac | The site lists Apple silicon only; not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | rotate | rotate | rotate |
| V4 | rotate | n/a | n/a |
| V5 | n/a | rotate | n/a |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | From the home page, one click reaches the download for this system | Two clicks or more, or a detour through another site (2026-12-09: two clicks everywhere) | No route from logos.co within the stop rule | UX-NAV-01 |
| installs | Getting the file needs no account, sign-in or extra tool | An account or extra tool is asked for | The file can't be obtained | |
| works | The link for this system points at the current release's file | It points at an older release or another system's file, the right one nearby | The link is broken | |
| understandable | The download page says what Basecamp is, its version and which systems it runs on, and its Install button downloads | On the download page, Install opens another site instead (macOS) | Nothing says which systems are supported | UX-NAV-01, UX-WORD-01 |
| documented | The site and the install guide describe the same route to the same file | Two routes (site: /basecamp; guide: GitHub release page) | The guide's route is broken | UX-DOC-01 |
| leads-on | The step ends on a page that offers the download for this system | It ends on a page with no download; the person must go elsewhere | Dead end | |

## Walkthrough
- Q1 Will they look for Basecamp on logos.co at all? (no: counts against the trigger, note only)
- Q2 Will they notice the Install Basecamp button? (findable)
- Q3 Will they read "Install Basecamp" as "get the file for this computer"? (understandable)
- Q4 After clicking, will they see the file for their system, or a page that names it? (understandable, leads-on)

## Platform notes
- linux: the button serves the x86_64 or aarch64 AppImage by the visitor's system; record the browser.
- macos: record whether Install downloads or opens GitHub (2026-12-09: GitHub, in Safari and Chrome).
- windows: record the exact file the button targets (2026-12-09: logos-basecamp-0.4.1-x86_64-setup.exe)
  and any cookie banner (none).

## Evidence to capture
find-download-01 home page with its Install button · -02 /basecamp with version and systems ·
-03 where the click lands · -04 the guide's download step.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
