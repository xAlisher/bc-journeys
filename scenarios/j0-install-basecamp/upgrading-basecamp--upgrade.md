---
id: j0.upgrade
journey: j0-install-basecamp
step: upgrade
branch: Upgrading Basecamp
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-01, UX-INST-02, UX-INST-03, UX-ERR-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I've got the new Basecamp, I want it to replace the old one, so I keep opening one Basecamp from the same place.
Card (read as is, no hints): "You've downloaded and checked the new Basecamp. Replace the version you have with it."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.

## Given
- The previous release installed as install-app left it (Linux: the AppImage in the downloads folder;
  macOS: in Applications; Windows: Install (recommended)), with one catalog app installed (2026-12-09: Token Lists 0.1.0).
- The new release downloaded and verified (main path 1 to 3 for the new version).
**Minimal guarantee:** if the upgrade stops part way, the old version still opens and the profile is untouched.

## Main path (intent, not UI)
1. Person quits the old Basecamp, or the installer handles it.
2. Person puts the new version where the old one was.
3. Person opens it from the launcher entry they used before.
Postcondition: one Basecamp, the new release, in the old place, opened by the old entry.

## Extensions
1a. Windows: the old one is still in the tray (its window was closed): "Logos Basecamp is still running. Close it and run this again.", then "Installation Aborted ... nothing was changed", with no word on the tray (logos-basecamp#633): 1a1 Quit from the tray icon; run the installer again. -> rejoin 2
2a. Linux: the new download gets "(1)" next to the old file; made executable and started, it moves the menu entry to the "(1)" file; the old 299 MB file stays. -> rejoin 3
2b. macOS: Finder asks Keep Both, Stop or Replace; after Replace, 0.4.0 is gone while Finder asks for Touch ID or the password: 2b1 approve; 2b2 the new copy is "damaged" again: run the Terminal commands again. -> rejoin 3
2c. Windows: installing over the old version leaves files the new one no longer ships (1,742 files, against 461 for a fresh install; logos-basecamp#635). -> rejoin 3
2d. Windows: uninstall the old version first, then install. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Old version quit first | All three runs, 2026-12-09 |
| V2 | Old version still running (Windows: in the tray) | Windows run, 2026-12-09 |
| V3 | Linux: the new file downloaded into the same folder | Browser "(1)" naming simulated, 2026-12-09 |
| V4 | Windows: uninstall first, then install | Checked with 0.4.1, 2026-12-09 |
| V5 | macOS: cancel the password prompt after Replace | Checks the minimal guarantee; not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | must |
| V3 | must | n/a | n/a |
| V4 | n/a | n/a | rotate |
| V5 | n/a | must | n/a |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Basecamp says a new version is out and how to get it | The person hears of it only outside Basecamp (all three, 2026-12-09) | | UX-INST-02 |
| installs | One action replaces the old version in place, nothing to redo | Steps repeat or old files stay (chmod again; Terminal commands again; the tray abort; leftover files) | It can't replace the old one without losing it or the profile | UX-INST-01, UX-INST-03 |
| works | The new version opens on the old profile, and the launcher entry opens the new version | The entry still opens the old version, or none | It doesn't open, or the minimal guarantee breaks (V5) | UX-INST-03 |
| understandable | The installer says it is upgrading from X to Y; a refusal says where Basecamp is running | It looks like a fresh install; the refusal doesn't mention the tray; "damaged" again, with nothing saying the commands are needed again; only the sidebar shows the change | | UX-INST-03, UX-ERR-01 |
| documented | The guide or the release notes say how to upgrade on this system | Neither does (logos-docs#695) | Their upgrade steps fail | UX-DOC-01 |
| leads-on | The new version opens on the home screen | | It stops before the home screen | UX-FLOW-01 |

## Walkthrough
- Q1 Will they think of replacing the old version, rather than keeping two? (no: upgrade-notice leads-on)
- Q2 Will they notice how to replace it (installer over it, Finder's Replace, the new file)? (findable)
- Q3 Will they link "still running" or "damaged" to what they must do? (understandable)
- Q4 Afterwards, will they see they now run the new version? (understandable, leads-on)

## Platform notes
- linux: record both file names in the folder afterwards and where the menu entry points.
- macos: record Finder's Replace dialog, the password prompt (it closed by itself after about 80 s
  unanswered on 2026-12-09), and whether 0.4.0 is in the Trash (it wasn't).
- windows: record whether the installer mentions the old version, the file count afterwards, and the
  installed-apps entry (one: Logos Basecamp 0.4.1).

## Evidence to capture
upgrade-01 the replace prompt or installer screen · -02 every refusal · -03 the folder afterwards ·
-04 the new version's home screen.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
