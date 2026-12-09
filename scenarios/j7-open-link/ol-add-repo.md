---
id: j7.ol-add-repo
journey: j7-open-link
step: ol-add-repo
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-ERR-01]
---

## Task card
When I decide to trust a repository a link names, I want to add it with one confirmation, so I can get to the app.
Card (read as is, no hints): "Add the repository this link is for."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.
Wait clock: the catalog refresh, expected 5 s, ceiling 30 s (proposed).

## Given
- Basecamp 0.4.1 running; a link that names a repository not yet added.

## Main path (intent, not UI)
1. Click the link.
2. Confirm adding the repository.
3. Go on to the app.
Postcondition: the repository is listed and its apps are findable, with one confirmation.

## Extensions
1a. 0.4.1: the repositories link opens Settings > Package Repositories with the Add field empty (Linux 2026-12-09). -> the person pastes a URL found elsewhere

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | basecamp://intent/basecamp.repositories.manage?p={add: url}, Basecamp running | Linux 2026-12-09 (lane L) |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The link lands where repositories are added | | It lands nowhere | UX-FLOW-01 |
| works | One confirmation adds the repository from the link | The URL must be pasted by hand | The link can't add it | UX-FLOW-01 |
| leads-on | It goes on to the linked app | The person searches for the app | | UX-FLOW-01 |

## Evidence to capture
ol-add-repo-01 the screen the link opens.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
