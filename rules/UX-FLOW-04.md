---
id: UX-FLOW-04
title: A shortcut keeps the facts the long way shows
area: FLOW                          # principle: controllability (ISO 9241-110)
level: should
checks: [understandable, works]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U15                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
A shorter path (an install from a link, a remembered choice, a background step, an update prompt) keeps in view what the full path shows: the source, who signed it, the version, what changes; the person can still say no or change the choice later; a background step that fails says what failed and what to do.

## Why
Fewer steps are fine; less information is not. A shortcut that hides the signer or the version asks for blind trust.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Put the shortcut next to the full flow.
2. List every fact the full flow shows; check each appears in the shortcut, and that the choice can be refused or changed later.
Expected: fails if a fact of the full flow is missing from the shortcut, or the choice can't be refused or undone.

## Fails
- Not recorded yet: cite this rule when a run meets it.

## Not to be confused with
- UX-INST-03 An upgrade names what it replaces: upgrades only; this rule is about any shortcut.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U15); reviewed and published the same day.
