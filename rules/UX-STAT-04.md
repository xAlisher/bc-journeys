---
id: UX-STAT-04
title: A page waiting on the chain keeps checking by itself
area: STAT                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [works, understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U3                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
A page whose content waits on the chain or an indexer (a transaction just sent, an account just funded) says what it waits for ("Not in a block yet") and refreshes on a timer until it shows the truth; nothing asks the person to reopen or restart.

## Why
A person who opens a result right after acting sees "not found" and concludes the action failed.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Open the result of an action immediately after it.
2. Wait without clicking; note whether the page reaches the true state by itself and how long it took.
Expected: fails if the page stays wrong until a click, a reopen or a restart.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-STAT-01: a wait the person started and watches; this rule is about pages that go stale.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U3); reviewed and published the same day.
