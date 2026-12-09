---
id: UX-INST-02
title: Basecamp says when an update exists, where people already look
area: INST                         # principle: self-descriptiveness (ISO 9241-110)
level: must
checks: [findable, works, installs, understandable, leads-on]
on_fail: friction                  # the j0 upgrade-notice scenario grades "nothing at all" as block
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Smith & Mosier 1986, 4.6/2 Notifying Users of Design Changes; 4.1/1 Indicating Status: http://hcibib.org/sam/4.html"
  - "Nielsen, 10 Usability Heuristics, #1 Visibility of system status: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "NN/g, Visibility of System Status: https://www.nngroup.com/articles/visibility-system-status/"
see_also: [UX-INST-03, UX-FLOW-01]
---

## Rule
Within one start after a newer Basecamp or app version is published, Basecamp shows it on a screen the
person sees without searching (home screen, sidebar or a notification), and the notice leads to the update.

## Why
A person who isn't told keeps an old version: fixes and security updates don't reach them, and apps
that need the new release stop working with no visible reason. Few people check release pages.

## Applies to / doesn't apply to
Applies: Basecamp itself and apps installed from a catalog. Doesn't: builds from source, and apps
sideloaded from a file (no source to check).

## How to test (procedure and expected result)
1. Install the previous release (and an app at an older version); publish or wait for a newer one.
2. Start Basecamp online; look only at what it shows without searching: home screen, sidebar, notifications.
3. Then open Settings and the app lists; record where, if anywhere, the newer version shows.
4. Follow the notice; record where it leads.
Expected: passes when 2 shows it and 4 leads to the update. Seen only at 3 is friction; seen nowhere fails.

## Passes
- None for Basecamp itself on 0.4.1. Apps: an UPGRADE badge on the app's tile in Applications leads to the update, but only once the person goes to look (friction) ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-20-041-applications-upgrade-badge.png)).

## Fails
- 0.4.0, five days after 0.4.1 shipped: nothing on the home screen or in Settings ([home](../evidence/2026-12-09/j0-linux/j0-lin-14-040-home-no-update-notice.png), [Settings](../evidence/2026-12-09/j0-linux/j0-lin-15-040-settings-version-no-update-check.png), [Windows](../evidence/2026-12-09/j0-windows/j0-win-31-040-settings-version.png), [macOS](../evidence/2026-12-09/j0-macos/j0-macos-upgrade-notice-040-home-real.png)); logos-basecamp#319.
- 0.4.1 has no update check; the Windows tray menu has only Show/Hide and Quit ([Settings](../evidence/2026-12-09/j0-windows/j0-win-49-041-settings-version-no-update-check.png), [tray](../evidence/2026-12-09/j0-windows/j0-win-50-041-tray-menu-show-hide-quit.png)). PR logos-basecamp#523 proposes a Check for updates button and a New version available notice.

## Not applicable
- A build the person made from source.

## Platform notes
Same on all three systems on 2026-12-09. On Windows the tray menu is one more place people look.

## Not to be confused with
- UX-STAT-01 Show that something is happening: status of a running action; this rule is about news the person hasn't asked for.
- UX-INST-03 Upgrades: this rule gets the person to an update; INST-03 covers the update itself.

## Known gaps / research
Checking for updates contacts a server. For a product that says "private by default", research how
to check without tracking (a fixed public file, no identifiers) and whether to ask first.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
