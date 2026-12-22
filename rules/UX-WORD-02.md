---
id: UX-WORD-02
title: Amounts are in the token's units; long keys are shortened, with copy
area: WORD                          # principle: conformity with user expectations (ISO 9241-110)
level: should
checks: [understandable]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U8                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
Balances, fees, tips and caps are shown in the token's own units (1.18 TestToken, not 1184813904), on every screen including explorers; long keys and hashes are shortened in the middle (FjTMPs…bj9e) with a copy control.

## Why
Base units make people misread amounts by orders of magnitude; full keys break layouts and can't be compared by eye.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Look at every number on each screen of the step.
2. Flag any number over 7 digits and any key shown in full without copy.
Expected: fails if an amount is in base units or a long key can't be copied.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-WORD-01 Names are plain and the same everywhere: names; this rule is about numbers and keys.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U8); reviewed and published the same day.
