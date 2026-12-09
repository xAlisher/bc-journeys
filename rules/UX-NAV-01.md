---
id: UX-NAV-01
title: A button or link leads straight to what it names
area: NAV                          # principle: conformity with user expectations (ISO 9241-110)
level: must
checks: [findable, understandable]
on_fail: friction
version: 1
status: published
reviewed: {by: alisher, on: 2026-12-09}
since: 2026-12-09
sources:
  - "WCAG 2.2 SC 2.4.4 Link Purpose (In Context) (A): https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html"
  - "Smith & Mosier 1986, 3.0/2 Minimal User Actions; 4.0/10 Clear Control Labels: http://hcibib.org/sam/3.html , http://hcibib.org/sam/4.html"
  - "GOV.UK Design System, Button: 'Write button text in sentence case, describing the action it performs': https://design-system.service.gov.uk/components/button/"
  - "NN/g, Writing Hyperlinks: https://www.nngroup.com/articles/writing-links/"
see_also: [UX-FLOW-01, UX-WORD-01]
---

## Rule
A control named for an action (Install, Download, Checksums and signatures) does that action, or opens
the one place where it is done, with nothing else to choose on the way.

## Why
People act on the label. When Install opens a page with a second Install button, or another site,
they wonder whether they clicked the wrong thing. A link named for signatures that leads to none
makes a careful person doubt the download it was meant to reassure them about.

## Applies to / doesn't apply to
Applies: buttons and links on the way to Basecamp (logos.co, the docs, the release page) and inside it.
Doesn't: links that name a page rather than an action ("Guides", "View all versions").

## How to test (procedure and expected result)
1. List each action-named control on the step, with its label.
2. Activate it once; record what happens: the named action starts, a page opens, or nothing.
3. If a page opens, count the further activations until the named action happens.
Expected: passes when 2 is the named action. One further activation on a page that offers only
that action is friction; more, or a result that never matches the label, fails.

## Passes
- logos.co/basecamp on Windows: Install Basecamp downloads `logos-basecamp-0.4.1-x86_64-setup.exe` at once ([screenshot](../evidence/2026-12-09/j0-windows/j0-win-02-basecamp-page-install-link.png)).
- The same button on Linux x86_64 downloads the AppImage ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-02-basecamp-page-v041.png)).

## Fails
- Every Install Basecamp button on the logos.co home page opens /basecamp, which has its own Install button ([screenshot](../evidence/2026-12-09/j0-linux/j0-lin-01-logos-home-install-button.png)).
- macOS: every Install button opens the GitHub release page in a new tab ([screenshot](../evidence/2026-12-09/j0-macos/j0-macos-find-download-basecamp-page.png)).
- "Checksums and signatures" opens a release with a checksum file and no signatures (logos-web#417; [screenshot](../evidence/2026-12-09/j0-windows/j0-win-07-get-started-checksums-guide.png)).

## Not applicable
- "View all versions" on logos.co/basecamp: it names a page, and opens one.

## Platform notes
The download button serves a different file per system: test each system, not one.

## Not to be confused with
- UX-FLOW-01 Each step ends by showing the next one: this rule is about where a control goes; FLOW-01 about what the person sees once its action is done.
- UX-WORD-01 Plain names: this rule asks whether the label matches the result, not whether its words are plain.

## Known gaps / research
Whether a detour through another site (GitHub) should count as one extra step or as a failure. Proposed: one extra step.

## Change log
- v1 2026-12-09: first draft, from the j0 runs of 2026-12-09.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
