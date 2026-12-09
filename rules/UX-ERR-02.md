---
id: UX-ERR-02
title: A message names the real cause
area: ERR                          # principle: self-descriptiveness (ISO 9241-110)
level: must
checks: [understandable]
on_fail: friction
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, 10 Usability Heuristics, #9 ('precisely indicate the problem'): https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "NN/g, Error-Message Guidelines ('Concisely and precisely describe the issue'): https://www.nngroup.com/articles/error-message-guidelines/"
  - "Smith & Mosier 1986, 4.3/1 Informative Error Messages: http://hcibib.org/sam/4.html"
  - "Bastien and Scapin 1993, Ergonomic Criteria, Error management: quality of error messages: https://hal.inria.fr/inria-00070012"
  - "WCAG 2.2 SC 3.3.1 Error Identification (A): https://www.w3.org/WAI/WCAG22/Understanding/error-identification.html"
see_also: [UX-ERR-01, UX-WORD-01]
---

## Rule
A message about a failure, or a count or status shown to the person, states what the software actually
detected; it doesn't blame the connection, the platform or the file when the check that failed was
something else.

## Why
A wrong cause sends people to fix the wrong thing: they restart their router, give up on their
system, or throw away a good download. It also teaches them to distrust every later message.

## Applies to / doesn't apply to
Applies: error messages, status lines and counts in Basecamp, its installer and the pages on the way.
Doesn't: the system's own messages, where only the step before them can help (UX-ERR-01).

## How to test (procedure and expected result)
1. When a message appears, find what actually failed: the log, the settings page that shows the
   detail, or a check of the stated cause (does the connection work? does the catalog have the build?).
2. Compare the message's cause with 1.
Expected: fails if they differ.

## Passes
- Windows: Settings, Package Repositories shows the real failure, curl error 60 on the certificate ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-38-041-repo-curl-error-60.png)). True, though not in plain words (UX-WORD-01).

## Fails
- Windows: Applications says "Couldn't reach the repositories ... Check your connection, then try again." while Edge on the same machine opens the same URL (logos-package-downloader#61; [message](../evidence/2026-12-09/j0-windows/j0-win-37-041-catalog-unreachable.png), [Edge](../evidence/2026-12-09/j0-windows/j0-win-41-edge-reaches-same-url.png)).
- Windows: Package Manager says "No configured repository publishes a build for windows-x86_64." while 17 of the catalog's 25 apps have Windows builds ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-55-041-package-manager-nothing-for-windows.png)).
- macOS: Details says Required Packages 0 / 2 while version 0.1.0 of both is installed ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-upgrade-apps-040-installed-010.png)).
- macOS calls the unsigned app "damaged"; the guide says it isn't ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-install-app-gatekeeper-damaged.png)). A system message: Basecamp can avoid it (UX-INST-01), not reword it.

## Not applicable
- A message that only reports success.

## Platform notes
None.

## Not to be confused with
- UX-ERR-01 A refusal says what to do: a message can name the real cause and still give no next step.
- UX-WORD-01 Plain names: curl error 60 is true but not plain.

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
