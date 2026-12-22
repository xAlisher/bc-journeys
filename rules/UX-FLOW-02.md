---
id: UX-FLOW-02
title: An empty or new thing says how to fill it
area: FLOW                          # principle: suitability for learning (ISO 9241-110)
level: should
checks: [leads-on, understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U10                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
An empty list, a new account or a fresh profile says what comes next and how, including what already works ("your other accounts can send to it").

## Why
A blank screen is a dead end for a newcomer.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Create a new wallet, account or profile.
2. Read every empty state; note whether each says the next step.
Expected: fails if an empty state says nothing about how to fill it.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-FLOW-01 Each step ends by showing the next one: after a task; this rule is about the start, when there is nothing yet.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U10); reviewed and published the same day.
