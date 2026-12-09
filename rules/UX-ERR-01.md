---
id: UX-ERR-01
title: A refusal says what happened and what to do, in plain words
area: ERR                          # principle: use error robustness (ISO 9241-110)
level: must
checks: [understandable]
on_fail: friction
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, 10 Usability Heuristics, #9 ('expressed in plain language (no error codes), precisely indicate the problem, and constructively suggest a solution'): https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "NN/g, Error-Message Guidelines: https://www.nngroup.com/articles/error-message-guidelines/"
  - "Smith & Mosier 1986, 4.3/1 Informative Error Messages; 4.3/4 Advisory Error Messages: http://hcibib.org/sam/4.html"
  - "WCAG 2.2 SC 3.3.1 Error Identification (A); SC 3.3.3 Error Suggestion (AA): https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html , https://www.w3.org/WAI/WCAG22/Understanding/error-suggestion.html"
  - "GOV.UK Design System, Error message: https://design-system.service.gov.uk/components/error-message/"
  - "Microsoft, Windows UX guidelines, Error messages: https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-error ; Apple HIG, Alerts: https://developer.apple.com/design/human-interface-guidelines/alerts"
see_also: [UX-ERR-02, UX-INST-01, UX-WORD-01]
---

## Rule
When Basecamp, its installer or the system refuses to go on, the message says in the person's words
what happened and the next action that works; where the refusal comes from the system and Basecamp
can't change it, the step before it says what will appear and what to do.

## Why
Smith & Mosier 4.3/1: display "what is wrong and what can be done about it". A bare refusal leaves a
newcomer two choices, give up or search the web, and on an install path the web's answers are often
"turn off the security check".

## Applies to / doesn't apply to
Applies: every refusal or stop on the journey, including the system's own (terminal, Gatekeeper,
SmartScreen, the installer). Doesn't: warnings the person can read and carry on past (UX-INST-03 covers
upgrade confirmations).

## How to test (procedure and expected result)
1. Trigger the refusal the scenario's extension names.
2. Copy the message word for word; list what it says happened and what it says to do.
3. Do only what it says; record whether that gets the person on.
4. If the message is the system's, check the page or guide the person saw just before it.
Expected: fails if 2 has no next action, if 3 doesn't work, or (for system messages) if 4 doesn't prepare them.

## Passes
- The install guide's troubleshooting entry for macOS's "damaged" dialog says why it appears and what to run (https://docs.logos.co/basecamp/install-logos-basecamp). It passes for guide readers; the dialog itself still fails.

## Fails
- Linux: `bash: ./logos-basecamp-x86_64.AppImage: Permission denied`, nothing more ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-08-terminal-permission-denied-then-logs.png)).
- macOS: "is damaged and can't be opened", with Move to Trash and Cancel only ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-install-app-gatekeeper-damaged.png)).
- Windows installer: "Logos Basecamp is still running. Close it and run this again.", with no word that it runs in the tray (logos-basecamp#633; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-34-upgrade-still-running-error.png)).
- Linux: a menu entry whose file moved disappears with no message (logos-basecamp#632; [screenshot](../evidence/2026-12-09/j0-linux/j0-lin-13-terminal-menu-entry-after-move.png)).

## Not applicable
- A confirmation the person can accept and carry on from.

## Platform notes
Most refusals on j0 are the system's (terminal, Gatekeeper, SmartScreen). The fix is usually to avoid
them (UX-INST-01) or to say beforehand what will appear, where the file is handed over.

## Not to be confused with
- UX-ERR-02 A message names the real cause: this rule asks for a next step; ERR-02 for a true cause.
  "Permission denied" is true but gives no next step; "damaged" fails both.

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
