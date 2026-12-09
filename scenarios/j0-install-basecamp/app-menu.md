---
id: j0.app-menu
journey: j0-install-basecamp
step: app-menu
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-01, UX-WORD-01, UX-ERR-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I want Basecamp again another day, I want to open it from where my other apps are, so I don't have to remember where the file is.
Card (read as is, no hints): "You closed Basecamp earlier. Open it again the way you open your other apps."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends. The guide doesn't cover this step: hitting it is block.

## Given
- first-launch done once on this profile (Linux: the first launch writes the menu entry).
- Basecamp quit (Windows: Quit from the tray icon; closing the window keeps it running).

## Main path (intent, not UI)
1. Person looks where their system lists apps (app menu, Start, the Apps view, the Dock).
2. Person recognises Basecamp by its name and icon.
3. Person opens it; it opens on the home screen.
Postcondition: Basecamp opened from the launcher, on the profile first-launch made.

## Extensions
1a. Linux: the AppImage was moved; the entry still points at the old place and GNOME-style menus drop it without a message: 1a1 start it once from the new place, which rewrites the entry. -> rejoin 1
2a. Linux: the entry shows Logos Basecamp with an empty icon (logos-basecamp#632). -> rejoin 3
2b. Linux: the distribution ships another app called Basecamp: two Basecamp entries (Omarchy). -> rejoin 3
2c. macOS: the Apps view lists every copy on the Mac, each as LogosBasecamp: 2c1 pick one. -> rejoin 3
3a. Basecamp is still running (tray, Dock): opening it brings the window back. -> done

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Opened from the launcher after a quit | Linux (gtk-launch) and Windows, 2026-12-09; macOS not done |
| V2 | Linux: the AppImage moved to another folder after the first start | Run 2026-12-09 |
| V3 | Opened while Basecamp still runs (Windows tray, macOS Dock) | Run 2026-12-09 |
| V4 | macOS: kept in the Dock, started from it when not running | Not run |
| V5 | Windows: the desktop shortcut | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | n/a | n/a |
| V3 | n/a | rotate | rotate |
| V4 | n/a | rotate | n/a |
| V5 | n/a | n/a | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The launcher lists it by name with its own icon | Listed without its icon (Linux), or among look-alikes | Not listed | UX-INST-01 |
| installs | The entry appears with nothing for the person to set up | The person has to create it | | UX-INST-01 |
| works | The entry opens Basecamp on the home screen, also after the file moved | The entry breaks after a move until Basecamp is started from the new place (Linux) | The entry never opens it | UX-INST-01 |
| understandable | It has one name everywhere, the product's (Logos Basecamp), and a broken entry says so | Another name in some places (LogosBasecamp on macOS); a broken entry vanishes silently (Linux) | | UX-WORD-01, UX-ERR-01 |
| documented | The guide says where Basecamp appears after installing and how to open it again | It doesn't (Linux, macOS; logos-docs#695) | | UX-DOC-01 |
| leads-on | It opens on the home screen, where the next journeys start | | It opens somewhere the person can't continue from | UX-FLOW-01 |

## Walkthrough
- Q1 Will they look for Basecamp in their launcher, not in the downloads folder? (no: first-launch leads-on)
- Q2 Will they spot it by name and icon? (findable)
- Q3 Will they recognise "LogosBasecamp", or an entry with no icon, as the app they installed? (understandable)
- Q4 Does it open on the home screen they saw before? (understandable, leads-on)

## Platform notes
- linux: record the menu used (2026-12-09: gtk-launch, as GNOME-style menus start entries) and where the
  entry points; the AppImage carries a 256 px icon it doesn't install.
- macos: no menu entry to write; record the names in Finder, the Apps view (macOS 26) and the Dock.
- windows: Start (Recently added, search "basecamp") and a desktop shortcut by default; a cold start
  took about 10 s on 2026-12-09.

## Evidence to capture
app-menu-01 the launcher with Basecamp listed · -02 the entry opened (home screen) · -03 after a move
(Linux) · -04 every name the system shows.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
