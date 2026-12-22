---
id: UX-LAY-01
title: Design-system controls, readable at every size
area: LAY                          # principle: conformity with user expectations (ISO 9241-110)
level: should
checks: [understandable, findable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U12                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Screens use the Logos design system's controls as they are; every icon is recognisable and every button's purpose clear at 1280, 700 and 390 px wide.

## Why
Custom controls drift from the rest of Basecamp, and an icon too small for its slot reads as decoration.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Screenshot each screen of the step at 1280, 700 and 390 px wide.
2. Note any icon you can't name and any button whose purpose isn't clear.
Expected: fails if an icon can't be recognised or a control is cut off or unclear at one of the sizes.

## Fails
- A 5x9 chevron icon in a 20 px box read as empty circles.

## Not to be confused with
- UX-NAV-01 A button or link leads straight to what it names: where it goes; this rule is about whether it can be read.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U12); reviewed and published the same day.
