---
id: j0.upgrade-data
journey: j0-install-basecamp
step: upgrade-data
branch: Upgrading Basecamp
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-03, UX-ERR-02, UX-DOC-01, UX-FLOW-01]
---

## Task card
When I've upgraded Basecamp, I want my profile, apps and their settings still there, so I carry on where I left off.
Card (read as is, no hints): "You just updated Basecamp. Check that everything you had before is still there and works."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- In the old version, on this profile: one catalog app installed and one of its settings changed
  (2026-12-09: Token Lists 0.1.0, its built-in list on, the token 1INCH turned on).
- The upgrade step done. Windows: no app can be installed today (logos-package-downloader#61), so V1 can't be set up there.
**Minimal guarantee:** the upgrade, and an uninstall before it, delete or reset nothing in the profile.

## Main path (intent, not UI)
1. Person opens the new version.
2. It opens their existing profile, without the setup screen.
3. Person opens an app they had and finds their setting.
Postcondition: the old profile, its apps and their data are in use in the new version.

## Extensions
2a. The welcome screen appears again, as for a new person. -> end "Profile not found". Not seen.
3a. An app uses Qt modules outside the new release's allowed list (0.4.1 release notes): it no longer opens. -> upgrade-apps (an update may fix it). Not tried.
3b. Windows: no app could be installed before the upgrade: only the profile carries over. -> rejoin upgrade-apps

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | One small catalog app with one changed setting | Linux and macOS, 2026-12-09 |
| V2 | Profile only, no apps | Windows, 2026-12-09 |
| V3 | An app using Qt modules outside the new allowed list | 0.4.1 release notes; not tried |
| V4 | Uninstall the old version first, then install the new | Windows, 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | n/a until #61 is fixed |
| V2 | rotate | rotate | must |
| V3 | rotate | rotate | n/a until #61 is fixed |
| V4 | n/a | n/a | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Nothing to find: the new version opens the old profile by itself | The person must point it at the old profile | The old profile can't be reached | UX-INST-03 |
| installs | Every app installed before is installed after | Some must be installed again | Apps are lost, or none could be installed on this system to keep (Windows, #61) | UX-INST-03 |
| works | The apps open with their data (Token Lists with 1INCH on) | An app opens but its data is reset | An app no longer opens (V3) | UX-INST-03 |
| understandable | Nothing needs explaining; an app that can't open after the upgrade says why | An app is missing or broken with no word why | | UX-ERR-02 |
| documented | The guide says an upgrade keeps the profile and apps | It only says the setup screen is skipped (all three) | | UX-DOC-01 |
| leads-on | After the upgrade, app updates are offered (upgrade-apps) | | Nothing can offer them (Windows: the catalog doesn't load) | UX-FLOW-01 |

## Walkthrough
- Q1 Will they check their apps after the upgrade? (no: upgrade leads-on)
- Q2 Will they find their app where it was (sidebar)? (findable)
- Q3 Will they recognise it as the same app, with their setting? (understandable)
- Q4 Will they see the new version is in use? Only the sidebar's version line says so. (understandable)

## Platform notes
- linux, macos: 0.4.0 and 0.4.1 share one profile folder; on a Mac with its own Basecamp running,
  run both test copies on one profile of their own (2026-12-09).
- windows: the profile sits in the user's roaming app data (Logos, LogosBasecamp); the uninstaller
  names only the program folder and the profile, with its keyring folder, stays.

## Evidence to capture
upgrade-data-01 the app and its setting before the upgrade · -02 the new version's first screen ·
-03 the same app and setting after · -04 (Windows) the profile folder after an uninstall.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
