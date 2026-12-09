---
id: UX-INST-03
title: An upgrade names what it replaces, keeps the rest, and fails safe
area: INST                         # principle: controllability and use error robustness (ISO 9241-110)
level: must
checks: [installs, works, understandable]
on_fail: friction                  # block when the profile, keys, apps or their data are lost
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Smith & Mosier 1986, 6.0/17 Warning Users of Potential Data Loss; 6.0/18 User Confirmation of Destructive Actions: http://hcibib.org/sam/6.html"
  - "Nielsen, 10 Usability Heuristics, #5 Error prevention ('present users with a confirmation option before they commit to the action'): https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "NN/g, Confirmation Dialogs Can Prevent User Errors: https://www.nngroup.com/articles/confirmation-dialog/"
  - "Microsoft, Windows UX guidelines, Confirmations: https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-confirm"
see_also: [UX-INST-01, UX-INST-02, UX-ERR-01]
---

## Rule
An upgrade of Basecamp or of an app says which version it replaces and what it will stop, replaces it
in place without leaving old files behind, and keeps the profile, apps and their data; when it can't
go ahead, it says why and leaves the old version working.

## Why
An upgrade touches everything a person has set up. If it looks like a fresh install they fear losing
it; if it stops part way with the old version already gone, they have nothing that works.

## Applies to / doesn't apply to
Applies: installers, the Linux and macOS replace-the-file routes, and app updates inside Basecamp.
Doesn't: a first install (UX-INST-01).

## How to test (procedure and expected result)
1. Set up the previous release with one catalog app and one changed setting.
2. Upgrade the way the system and the guide allow; record each screen, prompt and refusal.
3. Stop it part way once (cancel a prompt, leave the old one running); record what still opens.
4. Open the new version; check the profile, the app and the setting; list leftover files.
Expected: fails if 2 doesn't name the old version or what stops, if 3 leaves nothing that opens,
or if 4 loses anything or leaves old files to run.

## Passes
- 0.4.1 opens the profile made by 0.4.0 with the app and its setting kept, on all three systems ([Linux](../evidence/2026-12-09/j0-linux/j0-lin-19-041-token-lists-data-kept.png), [macOS](../evidence/2026-12-09/j0-macos/j0-macos-upgrade-data-token-lists-kept.png), [Windows](../evidence/2026-12-09/j0-windows/j0-win-36-upgrade-041-home-profile-kept.png)).
- 0.4.1's app upgrade dialog lists what is running and will be temporarily unloaded ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-21-041-upgrade-dialog-unloads-running.png)).
- The Windows installer, stopped because 0.4.0 still runs, changes nothing ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-35-upgrade-aborted.png)).

## Fails
- Windows: run over 0.4.0, the installer looks like a fresh install and leaves 1,742 files where a fresh install has 461 (logos-basecamp#635; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-39-upgrade-leftover-files-and-apps-entry.png)).
- macOS has no installer or updater, so an upgrade is Finder's Replace: 0.4.0 is gone before the new copy is in place, and the new copy is "damaged" again ([Replace](../evidence/2026-12-09/j0-macos/j0-macos-upgrade-finder-replace.png), [damaged](../evidence/2026-12-09/j0-macos/j0-macos-upgrade-gatekeeper-damaged-again.png)).
- Linux: the new download sits next to the old 299 MB file, which nothing removes ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-17-terminal-upgrade-leaves-old-file.png)).

## Not applicable
- Reinstalling the same version.

## Platform notes
- windows: Basecamp keeps running in the tray when its window closes, so "still running" is common.
- macos: whether an interrupted Replace leaves a working Basecamp is not yet tested (j0 upgrade, V5).

## Not to be confused with
- UX-INST-02 Update notices: how a person learns an update exists.
- UX-ERR-01 A refusal says what to do: the wording when an upgrade refuses (the tray case fails both).

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
