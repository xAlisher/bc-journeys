---
id: j0.first-launch
journey: j0-install-basecamp
step: first-launch
version: 3
status: draft
reviewed: {by: alisher, on: 2026-12-09}   # v2 reviewed; v3 awaits review
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-01, UX-STAT-01, UX-WORD-01, UX-ERR-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When Basecamp is installed, I want to open it the way I open other apps and see its window, with nothing else left open, so I can start using it.
Card (read as is, no hints): "Basecamp is installed. Open it."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- install-app's postcondition. A fresh profile: no earlier Basecamp data for this user. Network on.
- No other Basecamp running for this user.

## Main path (intent, not UI)
1. Person starts Basecamp the way they start other apps.
2. A Basecamp window shows, with progress if it isn't ready yet, after any system prompt.
Postcondition: Basecamp runs on its own and shows its first screen: Welcome on a fresh profile (welcome), the home screen otherwise.

## Extensions
1a. Linux: started from a terminal, Basecamp lives as long as the terminal; closing it quits Basecamp and its modules. -> rejoin 2
1b. The system is below the minimum (glibc older than 2.39 or no FUSE 3; an Intel Mac, or macOS older than 14): -> end "Basecamp can't run on this computer". Guide's troubleshooting; not run.
2a. Windows: no window and no splash for 1 to 4 minutes, then it opens behind other windows (logos-basecamp#634). -> rejoin 2
2b. Windows: Firewall asks whether logos_host (Publisher: Unknown) may use networks (logos-basecamp#636), once Let's go is clicked: 2b1 answer it (Cancel on 2026-12-09; Basecamp carried on). -> rejoin welcome
2c. A profile from an earlier release exists: the Welcome screen is skipped. -> rejoin home-screen (see upgrade-data)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, started the way install-app left it (terminal, `open`, installer finish page) | All three runs, 2026-12-09; Linux timed at 1.5 s on a rerun |
| V7 | Windows: started from Start search or the desktop shortcut, Basecamp started on this system before | Run 2026-12-09 (window within 8 s, in front) |
| V2 | Linux: double-click in a file manager | Not in the guide; not run |
| V3 | Linux below the minimum: glibc 2.38 (Ubuntu 22.04) | Guide's troubleshooting; not run |
| V4 | macOS below the minimum: macOS 13, or an Intel Mac | Guide's prerequisites; not run |
| V5 | Windows 10 | Listed as supported; not run |
| V6 | Offline at first start | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | n/a | n/a |
| V3 | rotate | n/a | n/a |
| V4 | n/a | rotate | n/a |
| V5 | n/a | n/a | rotate |
| V6 | rotate | rotate | rotate |
| V7 | n/a | n/a | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The system's normal start (double-click, launcher, installer finish page) opens it | Only a terminal command is described (Linux); a double-click shows only "damaged" until the Terminal commands (macOS) | No way to start it within the stop rule | UX-INST-01 |
| installs | It runs on every system the download page lists, with nothing else to install first | It needs more than the page says, met as an error (glibc 2.39 and FUSE 3; Apple silicon, macOS 14) | It won't run on a system the page lists | UX-INST-01, UX-ERR-01 |
| works | A window or progress shows within 10 s | Nothing shows for over 10 s, or the window opens behind others (Windows: 35 s to 4 min) | No window after 5 minutes | UX-STAT-01 |
| understandable | Starting is visible, nothing must stay open beside it, and any first-start prompt says why | A terminal that must stay open, filling with log lines; Firewall asks about logos_host unexplained; "Portable" on an installed build | | UX-STAT-01, UX-WORD-01 |
| documented | The guide says how to start it the normal way, what the first screen is, and the prompts met | Only a terminal command (Linux); the slow first start and the Firewall prompt are missing (Windows) | The guide's way to start it fails | UX-DOC-01 |
| leads-on | The window shows Basecamp's first screen (Welcome, or home on an existing profile) | Something else must be done before it shows | No first screen | UX-FLOW-01 |

## Walkthrough
- Q1 Will they try to open it right after installing? (no: install-app leads-on)
- Q2 Will they find how to start it? (findable)
- Q3 Will they understand any prompt the system shows on the way (Firewall, damaged)? (understandable)
- Q4 While it starts, will they see it working? (understandable, leads-on)

## Platform notes
- linux: record the start method and seconds to the first window (1.5 s on a rerun on 2026-12-09); about 150 log lines in the first 25 s.
- macos: one build, Apple silicon. On a Mac whose own Basecamp runs, start a test copy with its own
  profile (2026-12-09); time to window not recorded.
- windows: record seconds from the finish page to the window (2026-12-09: about 4 min, 1 min and
  35 s over three runs), whether it opens in front, the Firewall answer, and the sidebar's build label.

## Evidence to capture
first-launch-01 the start action · -02 what shows while it starts, with the time · -03 the first screen
(Welcome) · -05 every system prompt. The Welcome and home screens are now evidence for welcome and home-screen.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict; the 10 s
  threshold is new and was only timed on Windows.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
- v3 2026-12-09: split 2026-12-09, decided by Alisher: this step is now "Start it" (open it, the first wait, any OS or Firewall prompt) and ends when Basecamp's first screen shows; the Welcome choice and the home screen moved to the new steps welcome, welcome-advanced (side path) and home-screen. leads-on now judges that the first screen shows, works no longer needs the home screen. Linux start timed (1.5 s); Windows V7 added. Draft, for review.
