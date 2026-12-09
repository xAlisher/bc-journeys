---
id: j7.ol-trust
journey: j7-open-link
step: ol-trust
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-ERR-01, UX-FLOW-01]
---

## Task card
When a link wants an app from a repository I haven't added, I want to see who runs that repository and what is signed, so I can decide whether to trust it.
Card (read as is, no hints): "A page links to an app from another publisher's repository. Before adding it, find out who runs it."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.
Wait clock: none.

## Given
- Basecamp 0.4.1 running; a link that names a repository not yet added.

## Main path (intent, not UI)
1. Click the link.
2. Read who runs the repository and whether its packages are signed.
Postcondition: the person has seen the repository's name, owner and signing before anything is added.

## Extensions
1a. 0.4.1: a link can't name a repository. The nearest, basecamp://intent/basecamp.repositories.manage, opens Settings > Package Repositories and ignores what it carries (Linux 2026-12-09). -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | basecamp://intent/basecamp.repositories.manage with an add parameter, Basecamp running | Linux 2026-12-09 (lane L) |
| V2 | Basecamp closed (cold start) | not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The link shows the repository it names | | A link can't name a repository | UX-FLOW-01 |
| works | Name, owner and signing are shown before adding | Only after adding | Not shown at all | UX-ERR-01 |
| understandable | Basecamp says a link asked | Nothing says why the page opened | | UX-ERR-01 |

## Evidence to capture
ol-trust-01 the screen the link opens.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
