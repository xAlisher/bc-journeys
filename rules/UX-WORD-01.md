---
id: UX-WORD-01
title: Names are plain and the same everywhere
area: WORD                         # principle: conformity with user expectations (ISO 9241-110)
level: must
checks: [understandable]
on_fail: friction
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, 10 Usability Heuristics, #2 Match between system and the real world ('The design should speak the users' language'); #4 Consistency and standards: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Smith & Mosier 1986, 4.0/15 Consistent Wording; 1.4/19 Informative Labels ('Avoid inventing new jargon'): http://hcibib.org/sam/4.html , http://hcibib.org/sam/1.html"
  - "WCAG 2.2 SC 3.2.4 Consistent Identification (AA); SC 3.1.3 Unusual Words (AAA): https://www.w3.org/WAI/WCAG22/Understanding/consistent-identification.html , https://www.w3.org/WAI/WCAG22/Understanding/unusual-words.html"
  - "GOV.UK Service Manual, Writing for user interfaces: https://www.gov.uk/service-manual/design/writing-for-user-interfaces"
  - "Apple HIG, Writing: https://developer.apple.com/design/human-interface-guidelines/writing ; GNOME HIG, Writing style: https://developer.gnome.org/hig/guidelines/writing-style.html"
see_also: [UX-NAV-01, UX-ERR-02]
---

## Rule
The names a person sees for the product, its files, builds and processes say what the thing is in
everyday words, carry the version where versions differ, and are the same for the same thing in every place.

## Why
Build words (aarch64, unsigned, AppImage, portable, host) mean nothing to most people, or the wrong
thing: "unsigned" sounds broken, "Portable" says an installed copy isn't installed. A name that
changes from place to place makes people wonder whether it's the same app.

## Applies to / doesn't apply to
Applies: file names on the download path, the app's name in launchers, Finder and the Dock, labels in
Basecamp, process names that reach a system prompt. Doesn't: logs and terminal output meant for developers.

## How to test (procedure and expected result)
1. List every name the step shows for Basecamp, its file, its build and its processes.
2. For each, ask: would a newcomer know what it is? Does it carry the version where versions differ?
3. Compare names for the same thing across places.
Expected: fails on any no in 2, or any difference in 3.

## Passes
- Windows: Logos Basecamp, the same name in Start, on the desktop and in the installed apps list ([Start](../evidence/2026-12-09/j0-windows/j0-win-25-start-search-basecamp.png), [desktop](../evidence/2026-12-09/j0-windows/j0-win-26-desktop-shortcut.png)); the installer's file name carries the version.

## Fails
- Linux: `logos-basecamp-x86_64.AppImage`, no version and no word on what an AppImage is ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-03-release-041-assets-sha256.png)).
- macOS: `logos-basecamp-aarch64-unsigned.app.tar.gz` ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-download-file-release-notes.png)); the app is LogosBasecamp, without a space, in Finder, the Apps view and the Dock (logos-basecamp#637; [screenshot](../evidence/2026-12-09/j0-macos/j0-macos-app-menu-dock.png)).
- Windows: 0.4.1 installed with Install (recommended) says Portable build in Settings and the sidebar (logos-basecamp#637; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-49-041-settings-version-no-update-check.png)).
- Windows Firewall asks about logos_host, Publisher: Unknown (logos-basecamp#636; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-21-firewall-prompt-logos-host.png)).

## Not applicable
- Terminal log lines.

## Platform notes
macOS shows the bundle's name in Finder and the Dock; Windows shows the installer's product name.

## Not to be confused with
- UX-NAV-01 A control leads to what it names: about where a label leads, not its words.
- UX-ERR-02 The real cause: a message can be plain and still blame the wrong thing.

## Known gaps / research
Which architecture words, if any, newcomers recognise ("Apple silicon" yes; "aarch64" likely not). Test with people.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
