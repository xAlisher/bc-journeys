---
id: UX-STAT-06
title: Status badges name every state and lead to the fix
area: STAT                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable, leads-on]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U6                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
A status badge (network, wallet, explorer) names each state in words (SYNCING 40%, NOT SYNCING, NODE OFFLINE), its colour matches its health, and a click goes where it is fixed: a dialog saying what is wrong, what still works, and one button to fix it.

## Why
A colour without a word, or a badge that does nothing on click, leaves the person guessing what to do.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. List every state each badge can show (from the app's own text).
2. Reach each one on screen; click it; note where it leads.
Expected: fails if a state has no word, or the click leads nowhere useful.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-STAT-01: progress of a wait; this rule is about standing state.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U6); reviewed and published the same day.
