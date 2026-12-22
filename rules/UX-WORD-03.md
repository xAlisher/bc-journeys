---
id: UX-WORD-03
title: Say where a value came from and why a control is off
area: WORD                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U9                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
A value filled in by another app says where it came from ("From the app you picked. Check the key"); a disabled control has a visible reason nearby and says what it waits for, with the form still shown.

## Why
A greyed button with no reason looks broken; a value from another app with no source can't be trusted.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Find every disabled control and every value another app filled in.
2. Note whether a reason or a source is visible next to it.
Expected: fails if a disabled control has no visible reason, or a filled-in value no source.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-ERR-01: a refusal after an action; this rule is about controls that are off before one.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U9); reviewed and published the same day.
