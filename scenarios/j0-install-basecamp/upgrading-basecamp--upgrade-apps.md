---
id: j0.upgrade-apps
journey: j0-install-basecamp
step: upgrade-apps
branch: Upgrading Basecamp
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-02, UX-INST-03, UX-ERR-02, UX-DOC-01, UX-FLOW-01]
---

## Task card
When Basecamp has been upgraded, I want my apps updated to versions that work with it, so they keep working.
Card (read as is, no hints): "After updating Basecamp, make sure your apps are up to date too."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.

## Given
- upgrade-data's postcondition, with an app whose newer version is in the default catalog
  (2026-12-09: Token Lists 0.1.0, catalog 0.2.0, with token_list_module). Catalog reachable.
- Window 1280 x 800 unless the variant says otherwise.

## Main path (intent, not UI)
1. Person sees that an app has an update.
2. Person starts the update and confirms it.
3. The app and its modules update; the app opens with its data.
Postcondition: the app and its modules are at the catalog's newest compatible version, data kept.

## Extensions
1a. The update shows only as an UPGRADE badge in Applications and Package Manager; nothing on the home screen or sidebar. -> rejoin 2
1b. Windows: the catalog never loads (curl error 60): Applications says "Couldn't reach the repositories ... Check your connection", Package Manager "No configured repository publishes a build for windows-x86_64" (logos-package-downloader#61). -> end "No app updates on Windows"
2a. The confirmation says the package isn't signed ("Not everything here is from a publisher you trust"; catalog packages aren't signed yet): Upgrade anyway. -> rejoin 3
2b. The dialog is taller than the window and doesn't scroll; Install anyway is off-screen (900 px, 2026-12-08; logos-basecamp#619, fix in PR #624). -> end "Can't confirm", unless the window is made taller
2c. The app is open: the dialog lists what will be temporarily unloaded; updating Blockchain stops the node (logos-basecamp#605). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | One small app with an update, closed | Linux and macOS, 2026-12-09 |
| V2 | The app is open while it updates | 0.4.1 dialog lists what it unloads, 2026-12-09 |
| V3 | A short window (900 px high) | Muster 0.3.5 to 0.9.x, Linux, 2026-12-08 |
| V4 | An update that stops a running node (Blockchain) | logos-basecamp#605; restart not rechecked |
| V5 | Windows: the catalog loads at all | Fails on 0.4.0 and 0.4.1, 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | n/a until #61 is fixed |
| V2 | rotate | rotate | n/a until #61 is fixed |
| V3 | must | rotate | n/a until #61 is fixed |
| V4 | rotate | rotate | n/a until #61 is fixed |
| V5 | n/a | n/a | must |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | After the upgrade, the home screen or sidebar says which apps have updates | Only a badge in Applications or Package Manager | No update shows anywhere (Windows) | UX-INST-02 |
| installs | One confirmation, reachable at 900 px or taller, finishes the update within 1 minute | The confirm button is out of reach in a short window (V3), or extra steps | No app can be updated (Windows) | UX-INST-03 |
| works | The app reopens at the new version with its data | It stops something running (a node) without bringing it back or saying whether it will (V4) | Retrying fails the same way (Windows, also after a restart) | UX-INST-03 |
| understandable | The confirmation says what will change and stop; counts and messages are true | Untrue counts or warnings (Required Packages 0 / 2 while installed; a signer change for the bundled Storage module, #618); untrue causes (Windows) | | UX-INST-03, UX-ERR-02 |
| documented | A guide says how to update an installed app | None does (install guide; Install and load a module guide) | | UX-DOC-01 |
| leads-on | Basecamp still opens from the launcher afterwards (rejoin app-menu) | | It doesn't | UX-FLOW-01 |

## Walkthrough
- Q1 Will they think their apps need updating after Basecamp did? (no: upgrade-data leads-on)
- Q2 Will they notice the UPGRADE badge? (findable)
- Q3 Will they link "Upgrade anyway" and the unsigned warning to a normal update? (understandable)
- Q4 Will they see the app at the new version, with their data? (understandable, leads-on)

## Platform notes
- linux: record the window size; 2026-12-09 took under a minute at 1280 x 800.
- macos: about 9 s for Token Lists and its module on 2026-12-09.
- windows: record the Applications and Package Manager messages, and Settings, Package Repositories
  (where curl error 60 shows).

## Evidence to capture
upgrade-apps-01 where the update shows · -02 the confirmation dialog, whole · -03 the app after,
with its version and data · -04 (Windows) every catalog message.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs and the 2026-12-08 dialog finding. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
