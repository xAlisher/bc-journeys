---
id: UX-FLOW-01
title: Each step ends by showing the next one
area: FLOW                         # principle: suitability for the user's tasks (ISO 9241-110)
level: must
checks: [leads-on, findable]
on_fail: friction                  # block when the step is a dead end
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "Smith & Mosier 1986, 4.4/5 Guidance for Sequence Control ('At every point in a transaction sequence, provide guidance telling the user how to continue'); 3.0/7 Logical Transaction Sequences: http://hcibib.org/sam/4.html , http://hcibib.org/sam/3.html"
  - "GOV.UK Design System, Confirmation pages ('What happens next'): https://design-system.service.gov.uk/patterns/confirmation-pages/"
  - "GOV.UK Service Standard, point 2 Solve a whole problem for users: https://www.gov.uk/service-manual/service-standard/point-2-solve-a-whole-problem"
  - "Bastien and Scapin 1993, Ergonomic Criteria, Guidance: prompting: https://hal.inria.fr/inria-00070012"
see_also: [UX-NAV-01, UX-DOC-01]
---

## Rule
When a step finishes (a download, an install, a first start, an upgrade), the screen the person is
left on says or offers the next action for their system, without sending them to look for a guide.

## Why
A journey is a chain: each step that ends in silence is a place to stop. On j0 the silences sit
between the website, the file and the app, where no single screen owns the hand-off.

## Applies to / doesn't apply to
Applies: the last screen of each step, on the website, in the installer and in Basecamp. Doesn't:
the last step of a journey that ends in a done.

## How to test (procedure and expected result)
1. Finish the step the way the scenario's main path does.
2. Without opening anything else, read what the screen says or offers next.
3. Check that it is the next step for this system, and that doing it works.
Expected: fails if 2 is nothing (friction), or if there is no way on at all (block).

## Passes
- The Windows installer ends on a finish page with Run Logos Basecamp ticked ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-17-installer-finish.png)).
- Let's go on the welcome screen leads to the home screen ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-10-041-home-after-lets-go.png)).
- Outside Basecamp: Firefox's download opens a thanks page with the next step for the visitor's system (https://www.mozilla.org/en-US/firefox/download/thanks/).

## Fails
- After the download, logos.co/basecamp stays as it was, on all three systems ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-04-basecamp-page-get-started-links.png)).
- Linux: the download page doesn't say the file must be made executable; only the guide and the release notes do ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-07-guide-linux-chmod-and-launch.png)).
- Windows: after the upgrade, nothing can offer app updates; the catalog doesn't load (logos-package-downloader#61; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-37-041-catalog-unreachable.png)).

## Not applicable
- A step whose next step happens by itself (the new version opening the old profile).

## Platform notes
The next action differs per system (make executable, run the Terminal commands, run the installer):
the hand-off has to name the visitor's own.

## Not to be confused with
- UX-NAV-01 A control leads to what it names: about where a control goes, not what follows a finished step.
- UX-DOC-01 The guide: FLOW-01 asks the product to lead on; the guide is the fallback.

## Known gaps / research
None yet.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
