---
id: j5.share-link
journey: j5-publish-app
step: share-link
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: builder
rules: [UX-FLOW-01, UX-DOC-01]
---

## Task card
When my app is in my own repository, I want to share one link that gets it to people, so they don't have to set anything up first.
Card (read as is, no hints): "Make a link that opens your app in Basecamp, and try it on a Basecamp that hasn't added your repository."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends.
Wait clock: Basecamp's catalog load, expected 10 s, ceiling 60 s (proposed).

## Given
- The builder's app published in its own repository (logos-repo.json); a second Basecamp 0.4.1 that hasn't added it.

## Main path (intent, not UI)
1. Find out what link opens an app.
2. Click it on the other Basecamp.
Postcondition: the other Basecamp offers to add the repository and install the app.

## Extensions
2a. 0.4.1: basecamp://app/<package> for an app outside the added repositories shows only 'Couldn't Load App ... The shared library was not found.' (Linux 2026-12-09). -> the builder asks people to add the repository by hand

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | App in its own repository, link basecamp://app/swap_ui, repository not added | Linux 2026-12-09 (lane L) |
| V2 | Repository already added | not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | A guide gives the link form | Only seen in other pages' links | No way to learn it | UX-DOC-01 |
| works | The link leads to the install | Only after adding the repository by hand | Error only | UX-FLOW-01 |

## Evidence to capture
share-link-01 the other Basecamp after the click.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
