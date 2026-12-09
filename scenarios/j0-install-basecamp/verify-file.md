---
id: j0.verify-file
journey: j0-install-basecamp
step: verify-file
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-NAV-01, UX-INST-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I've downloaded Basecamp, I want to be sure it's the genuine file, so I don't install something tampered with.
Card (read as is, no hints): "Before installing, make sure the file you downloaded is the real one from Logos."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- download-file's postcondition: the file as the default browser left it, in the downloads folder.
- SHA256SUMS.txt not downloaded yet. Network on.

## Main path (intent, not UI)
1. Person finds out how to check the file.
2. Person gets the published value for this file.
3. Person works out their file's value and compares.
4. The result says plainly whether it matches.
Postcondition: the person knows the file matches the release, or knows it doesn't and stops.

## Extensions
1a. The site's "Checksums and signatures" link opens the GitHub release: a checksum file, no signatures. -> rejoin 2
2a. Windows: SHA256SUMS.txt sits under Assets, below the release notes; File Explorer hides the `.exe` and `.txt` endings the command names. -> rejoin 3
3a. macOS after Safari: the `.tar.gz` is in the Trash and the `.tar` isn't listed; `shasum -c` says no file was verified: 3a1 restore the `.tar.gz`, or download with another browser. -> rejoin 3
4a. No match: -> end "Don't install it; download again". Expected; not seen.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | The guide's command, on the file as the default browser saved it | All three runs, 2026-12-09 |
| V2 | macOS: Safari's download only (`.tar`, no `.tar.gz`) | Run 2026-12-09 |
| V3 | Compare with the value GitHub shows next to the file, without SHA256SUMS.txt | The release page shows each file's SHA-256 (2026-12-09); not run |
| V4 | A changed file (one byte altered): the check must say no match | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | n/a | must | n/a |
| V3 | rotate | rotate | rotate |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The system checks a signature itself, or the value and a how-to sit next to the download on logos.co | The value is only on the GitHub release, and working out the file's value takes a terminal (all three) | No published value | UX-FLOW-01 |
| installs | The check needs only tools that come with the system (sha256sum, shasum, Get-FileHash) | It needs an extra tool | It can't be done on this system | |
| works | The guide's check, on the file as the default browser saved it, says it matches | It matches only after a workaround (Safari: restore or download again) | A genuine file fails, or a changed file passes (V4) | UX-INST-01 |
| understandable | The result says match or no match in words (`sha256sum -c` prints OK), and links lead to what they name | 64 characters compared by eye; "Checksums and signatures" leads to no signatures | | UX-NAV-01 |
| documented | The guide's command works on the file the person has, on this version | It names a file the person doesn't have (macOS after Safari) | The command fails on a genuine file | UX-DOC-01 |
| leads-on | The guide's next step is installing | The person has to look up what comes next | | |

## Walkthrough
- Q1 Will a newcomer check the file at all? Nothing at the download asks them to. (no: download-file leads-on)
- Q2 Will they find the published value and how to check it? (findable)
- Q3 Will they link "Checksums and signatures" or SHA256SUMS.txt to "is this the real file"? (understandable)
- Q4 Will they get a plain match or no match? (understandable)

## Platform notes
- linux: `sha256sum -c SHA256SUMS.txt --ignore-missing` prints the file name and OK.
- macos: the guide's `shasum -a 256 <file>` prints a value to compare by eye; `shasum -a 256 -c
  SHA256SUMS.txt --ignore-missing` prints OK but isn't in the guide.
- windows: `Get-FileHash` comes with Windows PowerShell 5.1 and prints capitals; the list is lower case.
  Record how PowerShell was opened in the folder (the guide doesn't say).

## Evidence to capture
verify-file-01 where the published value is · -02 the command and its full output · -03 the guide's
verify step.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
