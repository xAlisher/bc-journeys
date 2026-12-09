---
id: UX-STAT-01
title: A wait shows that something is happening
area: STAT                         # principle: self-descriptiveness (ISO 9241-110)
level: must
checks: [works, understandable]
on_fail: friction
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Nielsen, Response Times: The 3 Important Limits (0.1 s, 1 s, 10 s): https://www.nngroup.com/articles/response-times-3-important-limits/"
  - "Nielsen, 10 Usability Heuristics, #1 Visibility of system status: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Smith & Mosier 1986, 4.1/1 Indicating Status; 4.2/2 Fast Response; 3.0/18 Appropriate Computer Response Time: http://hcibib.org/sam/4.html , http://hcibib.org/sam/3.html"
  - "NN/g, Progress Indicators Make a Slow System Less Insufferable: https://www.nngroup.com/articles/progress-indicators/"
  - "Apple HIG, Progress indicators: https://developer.apple.com/design/human-interface-guidelines/progress-indicators"
  - "GNOME HIG, Progress bars: https://developer.gnome.org/hig/patterns/feedback/progress-bars.html"
  - "Microsoft, Windows UX guidelines, Progress bars: https://learn.microsoft.com/en-us/windows/win32/uxguide/progress-bars"
see_also: [UX-INST-02, UX-ERR-01]
---

## Rule
Within 1 s of a person's action something visible responds, any wait longer than 10 s shows progress
(a window, a splash or a progress indicator) until the result is ready, and the resulting window
opens in front (proposed thresholds, from NN/g's response-time limits).

## Why
NN/g: "10 seconds is about the limit for keeping the user's attention focused on the dialogue." With
nothing on screen, people start the app again, wait in doubt, or decide it's broken.

## Applies to / doesn't apply to
Applies: starting Basecamp, installing, upgrading, loading a catalog. Doesn't: work Basecamp does in
the background without the person waiting on it.

## How to test (procedure and expected result)
1. Start the action with a stopwatch running.
2. Record the time to the first visible response and to the result, and what showed in between.
3. Record whether the result opened in front of other windows.
Expected: fails if 2 shows nothing for more than 1 s, or no progress during a wait over 10 s, or if 3 is no.

## Passes
- The Windows installer shows a progress bar while it copies, about 50 s ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-34-upgrade-still-running-error.png), behind the dialog).

## Fails
- Windows first start: no window and no splash for 1 to 4 minutes; Task Manager shows it running; then it opens behind the browser (logos-basecamp#634; [Task Manager](../evidence/2026-12-09/j0-windows/j0-win-19-taskmgr-details-stuck.png), [behind](../evidence/2026-12-09/j0-windows/j0-win-47-041-reinstall-run-opens-behind-window.png)).

## Not applicable
- A result that arrives within 1 s.

## Platform notes
Time to the first window wasn't recorded on Linux or macOS on 2026-12-09; record it.

## Not to be confused with
- UX-INST-02 Update notices: news the person didn't ask for; this rule is about a wait they started.
- UX-ERR-01 A refusal says what happened: when the wait ends in a failure.

## Known gaps / research
Whether 10 s fits a first start that also starts several module processes. Keep the threshold until
a run shows it can't be met with a splash.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
