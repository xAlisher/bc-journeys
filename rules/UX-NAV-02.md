---
id: UX-NAV-02
title: Esc cancels a dialog
area: NAV                          # principle: controllability (ISO 9241-110)
level: should
checks: [understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U14                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "WCAG 2.2 SC 2.1.2 No Keyboard Trap: https://www.w3.org/WAI/WCAG22/Understanding/no-keyboard-trap.html"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Every dialog and sheet closes on Esc with the same outcome as its Cancel: nothing applied, nothing half done; while a step runs, Esc does what Cancel does there, never a silent continue in the background.

## Why
Esc is how people leave a dialog on every desktop system; a dialog that ignores it, or applies something on it, surprises them.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Open each dialog on the step and press Esc.
2. Repeat while an action in it is running.
Expected: fails if Esc does nothing, or its outcome differs from Cancel.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-NAV-01: where a control leads; this rule is about leaving.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U14); reviewed and published the same day.
