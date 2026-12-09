---
id: j5.publish-repo
journey: j5-publish-app
step: publish-repo
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-NAV-01, UX-FLOW-01]
---

## Task card
When my package is signed, I want it in a repository of my own that any Basecamp can add, so people can install it.
Card (read as is, no hints): "Publish your package in your own repository, then add that repository in a fresh Basecamp and install your app from it."
Stop rule (effort clock, waits excluded): 20 minutes or 3 dead ends (proposed). Expected wait: GitHub raw files appear within 1 min; ceiling 10 min.

## Given
- The signed .lgx from sign. A GitHub account. A second, fresh Basecamp 0.4.1 profile for the installing side.

## Main path (intent, not UI)
1. Person hosts the .lgx at a public URL (a GitHub release).
2. Person builds `index.json` with the release tool and writes `logos-repo.json`.
3. Person publishes both at public URLs.
4. On a fresh Basecamp, a person adds the `logos-repo.json` URL, finds the app, installs and opens it.
Postcondition: the app installs from the builder's repository on a Basecamp that never saw it.

## Extensions
2a. The index stores each icon as a path next to `index.json` (`icons/<hash>.png`): hosting the index as a release asset would need the icons there too. 2a1 host `index.json` and `icons/` on the repository's main branch. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Hand-made repo: release asset + index.json and logos-repo.json on main, built with index.py | Run 2026-12-09 |
| V2 | The logos-modules-release-base template with its Actions | The spec points to it; not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | docs.logos.co has a publishing procedure | Only specs and READMEs on GitHub, linked from a reference | Nothing says how | UX-NAV-01 |
| installs | The other Basecamp adds the repository and installs the app | | It can't | |
| works | The app opens there | | | |
| understandable | The repository shows under its display name; the app under its own | | | UX-WORD-01 |
| documented | The docs walk through publishing as it works | No procedure on docs.logos.co | The procedure fails | UX-DOC-01 |
| leads-on | The docs continue to sharing a link | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they find the catalog spec and release tool from docs.logos.co? (only via the LGX reference's Further reading)
- Q4 Will they see it worked? (the repository and the app both listed in the other Basecamp)

## Evidence to capture
publish-repo-01 the repository · -02 Package Repositories with it added · -03 the app listed under it · -04 the app open.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
