---
id: UX-DOC-01
title: The guide matches what shipped and covers each route people take
area: DOC                          # principle: suitability for the user's tasks; learnability (ISO 9241-110)
level: must
checks: [documented]
on_fail: friction                  # block when the guide's steps fail on the current release
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, 10 Usability Heuristics, #10 Help and documentation ('focused on the user's task ... list concrete steps'): https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Smith & Mosier 1986, 4.4/1 Guidance Information Always Available; 4.6/2 Notifying Users of Design Changes: http://hcibib.org/sam/4.html"
  - "Diátaxis, How-to guides: https://diataxis.fr/how-to-guides/"
  - "GOV.UK Service Standard, point 2 Solve a whole problem for users: https://www.gov.uk/service-manual/service-standard/point-2-solve-a-whole-problem"
see_also: [UX-FLOW-01, UX-ERR-01]
---

## Rule
For the release people download today, the guide's steps for each supported system work as written,
name the files people actually get, and cover each route the product offers or forces on them:
install, upgrade, opening it again, and the warnings and prompts they meet on the way.

## Why
The guide is where a stuck person goes. If it names another file, skips the warning they're looking
at, or has no section for what they're doing (upgrading), it fails them at the moment they need it.

## Applies to / doesn't apply to
Applies: the install guide and any guide a step links to. Doesn't: release notes written for
developers, unless the product points people to them.

## How to test (procedure and expected result)
1. Follow the guide's steps for this system, word for word, on the current release.
2. Record each step that fails, each file name that differs, and each prompt or warning met that the guide doesn't mention.
3. List the routes the step offers (install, upgrade, reopen); check the guide has each.
Expected: a failing step in 1 fails (block); anything in 2 or a missing route in 3 is friction.
A version label older than the release, with steps that still work, is a note, not friction.

## Passes
- Windows: the guide's install steps match the installer: Install (recommended), Start menu entry, no administrator rights ([guide](../evidence/2026-12-09/j0-windows/j0-win-45-guide-next-step-run-setup.png), [installer](../evidence/2026-12-09/j0-windows/j0-win-15-installer-type.png)).
- Linux: the guide's verify command works unchanged on 0.4.1 ([guide](../evidence/2026-12-09/j0-linux/j0-lin-05-guide-download-and-verify-steps.png), [terminal](../evidence/2026-12-09/j0-linux/j0-lin-06-terminal-sha256sum-ok.png)).

## Fails
- Marked accurate for v0.4.0 on 0.4.1, with a 0.4.0 example file; no section on upgrading or on the app menu (logos-docs#695; [screenshot](../evidence/2026-12-09/j0-linux/j0-lin-11-guide-says-v040.png)).
- It doesn't mention Edge's download warning ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-03-edge-not-commonly-downloaded.png)), or the slow first start and the Firewall prompt on Windows.
- macOS: its shasum command names the `.tar.gz`, which Safari has already unpacked and moved to the Trash ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-verify-file-safari-no-such-file.png)).
- The site and the guide send people two ways to the same file (logos.co/basecamp, the GitHub release page).

## Not applicable
- A step with nothing to document (Basecamp opens the old profile by itself) still needs one line saying so.

## Platform notes
Check each system's section separately: on 2026-12-09 Windows matched and macOS didn't.

## Not to be confused with
- UX-FLOW-01 Each step shows the next one: the product should lead on by itself; the guide is the fallback.
- UX-ERR-01 A refusal says what to do: a guide's troubleshooting entry helps only people who find it.

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
