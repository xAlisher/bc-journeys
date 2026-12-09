---
id: j0.welcome-advanced
journey: j0-install-basecamp
step: welcome-advanced
branch: Advanced setup
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-WORD-01, UX-ERR-02, UX-STAT-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I'd rather choose how Basecamp gets its apps, I want to see what each option means and what it runs on my computer, so I can change the defaults without breaking anything.
Card (read as is, no hints): "On the first screen, choose the advanced way. Find out what it lets you change, try another choice, go back once, then finish and reach the home screen."
Stop rule (effort clock, waits excluded): 5 minutes (proposed) or 2 dead ends. The guide covers this step: hitting it means open the guide; done with it, understandable is at least friction.

## Given
- welcome's precondition: a fresh profile on the Welcome screen. Network on.

## Main path (intent, not UI)
1. Person opens Advanced setup and reads the download choices and their defaults.
2. Person keeps or changes them, and goes back once to check they can.
3. If a storage node is chosen, person waits until it runs.
4. Person finishes and reaches the home screen.
Postcondition: the chosen download source is saved (Settings, Package Repositories shows it) and the home screen shows.

## Extensions
2a. Person clears every source: the finish button turns off with "Pick at least one to continue". -> rejoin 2
2b. Person clears GitHub (Logos Storage alone): setup finishes without a warning; Applications then lists 11 of 25 official apps (Linux, 2026-12-09). -> rejoin 4, with fewer apps
2c. Person clears Logos Storage: the storage step is skipped; a storage node started earlier is unloaded (Linux log, 2026-12-09). -> rejoin 4
3a. The storage node doesn't start: not seen (it ran within 2 s on all three, 2026-12-09); the run records what shows.
2d. Back from the first step: back to Welcome, choices kept. -> rejoin welcome

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Defaults kept (GitHub and Logos Storage) | macOS, Windows, 2026-12-09 |
| V2 | GitHub only | Linux, 2026-12-09 |
| V3 | Logos Storage only | Linux, 2026-12-09 |
| V4 | Nothing ticked | Linux, 2026-12-09 |
| V5 | Back to Welcome and in again | Linux, macOS, Windows, 2026-12-09 |
| V6 | Offline, Logos Storage ticked | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | must | rotate | rotate |
| V4 | rotate | rotate | rotate |
| V5 | must | must | must |
| V6 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Advanced setup is on the Welcome screen and its options are on one screen | Options sit behind more menus | No way in | UX-FLOW-01 |
| installs | A chosen storage node comes with Basecamp; nothing to install | Something must be installed first | | |
| works | Each choice is saved as shown, the storage node runs within 1 minute (the screen's own promise), Back keeps the choices | The node takes longer, with progress | The node never starts, or a choice isn't saved | UX-STAT-01 |
| understandable | Each option says what it does and what it runs; a choice that hides apps (Logos Storage alone) says so before finishing; the place to change it later is named as Settings shows it | An option's consequence is unsaid (apps missing), or the named place doesn't match Settings | | UX-WORD-01, UX-ERR-02 |
| documented | The guide explains the options, the defaults and which to keep | It doesn't, or describes other options | | UX-DOC-01 |
| leads-on | Finishing lands on the home screen | More setup follows | Stuck in setup | UX-FLOW-01 |

## Walkthrough
- Q1 Will they open Advanced setup when unsure what Let's go does? (no: welcome understandable)
- Q2 Will they see what can be changed and how to go back? (findable)
- Q3 Will they know what "Runs a storage node on this computer" means for them, and that GitHub keeps most apps? (understandable)
- Q4 Will they see the node is running and that setup is done? (understandable, leads-on)

## Platform notes
- all: record the saved `downloadSource` (any, http) from the profile's package_downloader repositories.json, and
  whether the storage module started or was unloaded (the run log).
- macos: the firewall was off on the test Mac (2026-12-09); with it on, a storage node may raise a prompt (not run).
- windows: a Firewall prompt for the storage node is possible on a system that hasn't met it (not seen on the snapshot, 2026-12-09).

## Evidence to capture
welcome-advanced-01 the download choices with defaults · -02 the storage step running · -03 nothing ticked ·
-04 back on Welcome · -05 home after finishing · -06 with Logos Storage alone, the Applications count.

## Change log
- v1 2026-12-09: first draft, a new side path split out of first-launch (decided by Alisher); from the 2026-12-09 runs of 0.4.1 on Linux, macOS and Windows with fresh profiles.
