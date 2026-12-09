---
id: UX-INST-01
title: Basecamp arrives and opens like the system's other apps
area: INST                         # principle: conformity with user expectations (ISO 9241-110)
level: must
checks: [installs, works, findable]
on_fail: friction                  # block only when it can't be made to run on a supported system
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, 10 Usability Heuristics, #4 Consistency and standards ('Follow platform and industry conventions'): https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Apple, Notarizing macOS software before distribution: https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution"
  - "Apple Platform Security, Gatekeeper and runtime protection: https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web"
  - "Microsoft, Microsoft Defender SmartScreen: https://learn.microsoft.com/en-us/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/"
  - "freedesktop.org, Desktop Entry Specification and Icon Theme Specification: https://specifications.freedesktop.org/desktop-entry-spec/latest/ , https://specifications.freedesktop.org/icon-theme-spec/latest/"
  - "AppImage documentation, Quickstart: https://docs.appimage.org/introduction/quickstart.html"
see_also: [UX-ERR-01, UX-INST-03]
---

## Rule
On each supported system, the downloaded Basecamp passes the browser's and the system's checks and
opens with the system's normal open action, and afterwards the system's app launcher lists it by name
with its own icon, also after the file moves.

## Why
Every step other apps don't need (a terminal command, a security override) is a place where a newcomer
stops, or learns to click through security warnings. The launcher is where people look the second time.

## Applies to / doesn't apply to
Applies: the release files on logos.co and the GitHub release, from download to the second start.
Doesn't: builds from source.

## How to test (procedure and expected result)
1. As a new user, download the file with the default browser and open it the system's normal way.
2. Record every prompt, refusal and extra action until Basecamp's first window.
3. Quit; find Basecamp in the launcher (app menu, Start, Apps view) and open it from there.
4. Linux: move the file to another folder; open it from the launcher again.
Expected: fails if 2 needs more than the system's standard one-time confirmation, if 3 shows no name
or icon, or if 4 breaks the entry.

## Passes
- Windows: the installer opens on a double-click, without an administrator prompt ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-15-installer-type.png)); Start lists Logos Basecamp with its icon ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-25-start-search-basecamp.png)).
- macOS: the Apps view lists Basecamp with its icon ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-app-menu-apps-search.png)).

## Fails
- Linux: the AppImage says Permission denied until `chmod +x` (logos-basecamp#613; [screenshot](../evidence/2026-12-09/j0-linux/j0-lin-08-terminal-permission-denied-then-logs.png)).
- macOS: "damaged and can't be opened" until two Terminal commands (logos-basecamp#27; [screenshot](../evidence/2026-12-09/j0-macos/j0-macos-install-app-gatekeeper-damaged.png)).
- Windows: Edge holds the unsigned installer, Publisher: Unknown (logos-basecamp#28; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-05-edge-publisher-unknown.png)).
- Linux: the menu entry has an empty icon, and is dropped once the file moves (logos-basecamp#632; [icon](../evidence/2026-12-09/j0-linux/j0-lin-12-app-menu-entry-no-icon.png), [moved](../evidence/2026-12-09/j0-linux/j0-lin-13-terminal-menu-entry-after-move.png)).

## Not applicable
- A system below the release's stated minimum (that is the prerequisite's job, and UX-ERR-01's).

## Platform notes
- linux: an AppImage needs the execute bit by design; the release can ship so that a person needn't set it (as #613 proposes), and the first start can install the icon the entry names.
- macos: Gatekeeper opens notarized apps after one confirmation; an unsigned download gets the "damaged" dialog.
- windows: SmartScreen weighs a download's signature and reputation.

## Not to be confused with
- UX-ERR-01 A refusal says what happened: this rule asks for no refusal; ERR-01 for a good one when there is.
- UX-INST-03 Upgrades: this rule covers the first install; INST-03 replacing one.

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
