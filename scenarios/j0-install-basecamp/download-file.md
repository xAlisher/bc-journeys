---
id: j0.download-file
journey: j0-install-basecamp
step: download-file
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-NAV-01, UX-INST-01, UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I've found the Basecamp download, I want the right file for my computer, so I can install it.
Card (read as is, no hints): "Download Basecamp for this computer, then find the file you got."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends without the guide.

## Given
- find-download's postcondition: one action from the download, in the system's default browser
  with its default settings.
- No earlier Basecamp file in the downloads folder (V1, V2).

## Main path (intent, not UI)
1. Person picks the file for their system.
2. The browser downloads it, with at most its usual confirmation.
3. Person finds the file and can tell it's the one they wanted.
Postcondition: the file for this system, as published, is in the downloads folder.

## Extensions
1a. macOS: the Mac file is one of seven under Assets, below the release notes: 1a1 pick the `.app.tar.gz`. -> rejoin 2
2a. Windows Edge: "isn't commonly downloaded": 2a1 the download's menu, Keep; 2a2 a dialog says SmartScreen couldn't verify it, Publisher: Unknown, Delete as the main button: Keep anyway behind its arrow. -> rejoin 3
2b. macOS Safari (default "open safe files"): unpacks it to a 298.9 MB `.tar` and moves the `.tar.gz` to the Trash. -> rejoin 3 (see verify-file 3a)
2c. A same-named file is already there: the browser adds "(1)". -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | The system's default browser, default settings | Safari and Edge, 2026-12-09; Linux browser not recorded |
| V2 | Another common browser (Chrome) | Chrome on macOS, 2026-12-09 |
| V3 | An earlier release's file of the same name already there | Chrome "(1)" on macOS; Linux names simulated |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | must | rotate |
| V3 | rotate | rotate | n/a: the installer's name carries the version |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The file for this system is the one handed over, or marked among others | Picked from a list with no marker (macOS: one of seven) | The person can't tell which file is theirs | UX-NAV-01 |
| installs | The browser keeps the file as published, with at most one confirmation | The browser changes or holds it: Safari unpacks it; Edge needs three clicks to keep it | The browser deletes it with no way to keep it | UX-INST-01 |
| works | The file is complete and from this release | | Incomplete, or another system's file | |
| understandable | The file name and the page say what it is in plain words: system and version | Jargon or no version: AppImage, aarch64, unsigned; a warning to read past (Publisher: Unknown) | | UX-WORD-01, UX-INST-01 |
| documented | The guide names the file the person ends up with and the warnings met on the way | It names another file (Safari's `.tar`; a 0.4.0 example) or skips a warning (Edge) | The guide's file isn't in the release | UX-DOC-01 |
| leads-on | After the download, the next step for this system is shown (proposed: on the page, or a page it opens) | The page stays as it was (all three, 2026-12-09) | | UX-FLOW-01 |

## Walkthrough
- Q1 Will they expect to download a file, not an app store entry? (no: find-download leads-on)
- Q2 Will they notice which file is theirs? (findable)
- Q3 Will they link the file name to their computer (AppImage, aarch64, setup.exe)? (understandable)
- Q4 After the download, will they see it worked and what comes next? (understandable, leads-on)

## Platform notes
- linux: 0.4.1 AppImages are 116 MB (x86_64) and 115 MB (aarch64), down from 299 and 291 MB; no version in the name.
- macos: record Safari's "Open safe files after downloading" setting and what lands in Downloads
  (`.tar` 298.9 MB or `.tar.gz` 97.1 MB). Safari opens SHA256SUMS.txt in TextEdit.
- windows: record each Edge prompt in order; the 0.4.1 installer is 64.2 MB.

## Evidence to capture
download-file-01 where the file was picked · -02 each browser prompt · -03 the downloads folder with
names and sizes · -04 the page after the download.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Re-grades one cell: Windows installs
  (Edge's three clicks to keep the file) would be friction; the run said pass and graded it under understandable.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
