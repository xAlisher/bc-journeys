---
id: UX-STAT-02
title: A slow action says so until its result is on screen
area: STAT                          # principle: self-descriptiveness (ISO 9241-110)
level: should
checks: [understandable, works]
on_fail: friction
version: 1
status: published
since: 2026-12-22
runbook: U1                         # the app-review runbook item this rule carries (rules/index.yaml)
sources:
  - "Nielsen, Response Times: The 3 Important Limits: https://www.nngroup.com/articles/response-times-3-important-limits/"
  - "Nielsen, 10 Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/"
  - "Basecamp app builds, reviews and filmed demos (LEZ Wallet, Blockchain app bridge, design system), December 2026"
---

## Rule
The control that started an action that touches a module changes within 100 ms (disabled, with a progress label such as "Sending…") and stays that way until the result is visible on screen, not only until the call returns; it clears on the result, on an error, or after a cap (2 minutes, proposed) so it can't stick.

## Why
A call can return at once while its result appears seconds later. Without a held state people click again and start the action twice.

## Applies to / doesn't apply to
Applies: the screens of Basecamp apps and the shell on steps that touch them (rules/index.yaml `app: true`).
Doesn't: the website, the docs, or the system's own dialogs.

## How to test (procedure and expected result)
1. Click every action that touches a module; note the time to the first change of the control.
2. Keep watching until the result is on screen; note whether the control stayed changed the whole time.
Expected: fails if the control doesn't change within 100 ms, or returns to normal before the result is visible.

## Fails
- A new private LEZ account appeared 1 to 23 s once the create request had returned, while the button was already back to normal.

## Not to be confused with
- UX-STAT-01 A wait shows that something is happening: any wait; this rule is about the control the person pressed.

## Change log
- v1 2026-12-22: carried over from the app-review runbook (U1); reviewed and published the same day.
