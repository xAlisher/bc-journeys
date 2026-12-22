---
id: UX-DEF-01
title: The default is the choice that works
area: DEF                          # principle: suitability for the task (ISO 9241-110)
level: should
checks: [works, understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U4                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Smith & Mosier 1986, Guidelines for Designing User Interface Software: http://hcibib.org/sam/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Every preset choice is the one most likely to succeed: the account that can pay (largest balance), the working network, the market fee, an empty amount with Max offered; it follows a mode change until the person picks one themselves.

## Why
A default that fails (the first account by address, with zero balance) turns the first attempt into an error.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Open the form with a zero-balance account first in the list.
2. Try to complete the task without touching the preset fields.
Expected: fails if the task can't be completed with the defaults when a working choice exists.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-ERR-01: what a refusal says; this rule is about not walking into one.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U4); reviewed and published the same day.
