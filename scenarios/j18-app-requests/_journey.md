---
id: j18
journey: j18-app-requests
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j18 Answer a request from another app

**Goal (job story).** When one app needs something another app has (an account, a signature), I want to pick which app answers, once or for good, so I stay in control of my apps.

**Persona.** `non-technical`. **Trigger.** An app or a web link asks Basecamp for something another app provides.

**Success guarantee.** The request is answered by the app the person picked, they're back where they were, and a remembered choice can be seen and changed in Settings.

**Minimal guarantee.** No app answers without the person's choice; a link from the web never sets a remembered choice.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Do something that needs another app | [ir-start](ir-start.md) |
| 2 | Pick which app answers | [ir-choose](ir-choose.md) |
| 3 | Choose: only this time, or always | [ir-remember](ir-remember.md) |
| 4 | The app answers | [ir-answer](ir-answer.md) |
| 5 | Next time it answers by itself, with a notice | [ir-auto](ir-auto.md) |
| 6 | See and change remembered choices | [ir-settings](ir-settings.md) |

## Extensions (the branches in journeys.yaml)

1a. *Did it start in an app?* From a web link -> branch **A request from a web link**: [ir-link](a-request-from-a-web-link--ir-link.md), [ir-link-pick](a-request-from-a-web-link--ir-link-pick.md). -> rejoin 4



## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
