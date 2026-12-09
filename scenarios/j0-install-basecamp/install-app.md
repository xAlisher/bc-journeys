---
id: j0.install-app
journey: j0-install-basecamp
step: install-app
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-01, UX-ERR-01, UX-ERR-02, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I've downloaded Basecamp and checked the file, I want to install it like any other app, so I can open it.
Card (read as is, no hints): "You downloaded Basecamp and checked the file. Install it on this computer."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- The file from download-file, its checksum matched (verify-file), untouched in the downloads folder.
- No Basecamp installed for this user (V1). macOS: the file carries the browser's download flag.

## Main path (intent, not UI)
1. Person opens the downloaded file the way their system opens apps.
2. Person puts Basecamp where their system keeps apps, or lets an installer do it.
3. The system lets it run: nothing stands between the person and Basecamp's first window.
Postcondition: Basecamp sits in a stable place (not only the downloads folder) and the system will start it.

## Extensions
1a. Linux: as downloaded the AppImage won't run; a terminal says only Permission denied: 1a1 the guide's `chmod +x`. -> rejoin 3
1b. macOS: "LogosBasecamp is damaged and can't be opened", with Move to Trash and Cancel only: 1b1 the guide's two Terminal commands. -> rejoin 3
1c. Windows: SmartScreen "Windows protected your PC" (the guide warns; not shown in two runs): 1c1 More info, Run anyway. -> rejoin 2
2a. macOS: moving the unpacked app into Applications asks for Touch ID or the password: 2a1 approve. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh user, default browser, file as downloaded | All three runs, 2026-12-09 |
| V2 | Linux: started from a terminal, as the guide says | Run 2026-12-09 |
| V3 | Linux: started with a double-click in a file manager | Not in the guide; not run |
| V4 | macOS: moved to Applications before the commands | Guide's option; run 2026-12-09 |
| V5 | Windows: Portable (extract only) instead of Install | Installer offers it; not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | n/a | n/a |
| V3 | must | n/a | n/a |
| V4 | n/a | must | n/a |
| V5 | n/a | n/a | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Opening it the system's normal way is all it takes, or where the file is handed over it says what else to do | Only the guide or release notes say how (chmod; Terminal commands) | Nothing the person can reach says how | UX-FLOW-01 |
| installs | The system's normal open action installs it, plus at most one standard confirmation | One or more extra documented actions (chmod; password and two commands), or it stays in the downloads folder | Can't be installed on a supported system | UX-INST-01 |
| works | Once installed, the system starts it with its normal open action | Starts only after the extra actions | Never starts on a supported system | UX-INST-01 |
| understandable | Any refusal says what happened and what to do, in plain words | A raw or untrue refusal (Permission denied; "damaged") | Nothing happens and nothing says why | UX-ERR-01, UX-ERR-02 |
| documented | The guide's steps for this system work as written on this version, and name every prompt met | Steps work but a prompt the person meets isn't in the guide | The guide's steps fail | UX-DOC-01 |
| leads-on | The first window, or an offer to start Basecamp, follows | The person goes back to the guide to learn how to start it | Dead end | UX-FLOW-01 |

## Walkthrough
- Q1 Will they try to install the file rather than just open it? (no: download-file leads-on)
- Q2 Will they notice the extra action (exec bit, Terminal commands) is needed? (findable)
- Q3 Will they link Permission denied or "damaged" to that action? (understandable)
- Q4 After it, will they see the system now accepts the app? (understandable, leads-on)

## Platform notes
- linux: record the start method; nothing moves the file out of the downloads folder (2026-12-09).
- macos: Archive Utility unpacks it to a 297 MB app; the commands print nothing. On a Mac whose own
  Basecamp is running, use a test copy with its own profile.
- windows: record SmartScreen (absent twice on 2026-12-09), the installer screens, any admin prompt
  (none), time to the first screen (about 25 s) and copy time (about 50 s).

## Evidence to capture
install-app-01 the file as the system shows it · -02 the first open attempt · -03 each prompt or
refusal · -04 where Basecamp ends up · terminal output, if any.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Re-grades one cell: macOS documented
  (the Finder password prompt isn't in the guide) would be friction; the run said pass.
- v1 reviewed 2026-12-09 by alisher: thresholds accepted (stop rule, one system confirmation, silent failure = block, guide names every prompt).
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
