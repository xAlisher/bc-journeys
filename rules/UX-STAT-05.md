---
id: UX-STAT-05
title: Nothing is shown as known before it is known, and nothing flashes
area: STAT                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U5                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Content that depends on unknown state shows only once a real query has answered; while loading the screen says it is checking, and no block appears and then vanishes.

## Why
A guess shown as a fact (a balance of 0, a warning that then disappears) makes people act on wrong information.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Open the screen on a slow or cold start (node still syncing, module just loaded).
2. Watch the first seconds; note anything that appears and then disappears or changes meaning.
Expected: fails if a value or warning is shown before its source answered, or content flashes.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-ERR-02 A message names the real cause: wrong text after a failure; this rule is about state shown too early.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U5); reviewed and published the same day.
