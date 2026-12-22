---
id: UX-FLOW-03
title: Every result is one click from its proof
area: FLOW                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable, leads-on]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U11                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
An irreversible action (send, deposit, publish) ends in a notice with the transaction hash, copy, and a link to its record in an explorer; an account page links to its explorer page.

## Why
Without proof the person can't check or show someone that it happened.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Complete each irreversible action on the step.
2. From its result, try to reach the on-chain record in one click.
Expected: fails if the record takes more than one click or can't be reached.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-FLOW-01: the next step; this rule is about evidence of the last one.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U11); reviewed and published the same day.
