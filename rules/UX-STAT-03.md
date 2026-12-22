---
id: UX-STAT-03
title: Long work shows elapsed time and what is happening
area: STAT                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U2                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "NN/g, Progress Indicators Make a Slow System Less Insufferable: https://www.nngroup.com/articles/progress-indicators/"
  - "Nielsen, Response Times: The 3 Important Limits: https://www.nngroup.com/articles/response-times-3-important-limits/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Work that takes more than about 5 s (proofs, deposits, syncs) shows a counter or the current step ("Generating proof… 4:12. It can take several minutes.", "Step 1 of 2"), any badge mirrors it, and the form can't change the work in flight.

## Why
A spinner alone over minutes reads as a hang; a count and a step say it is alive and how far it is.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Start each action that takes more than 5 s.
2. Record what the screen shows each minute, and try to change the form meanwhile.
Expected: fails if a wait over 5 s shows no counter or step, or the form can still be changed mid-work.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-STAT-01: any visible response; this rule asks for elapsed time and the step, on long work.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U2); reviewed and published the same day.
