---
id: j5.package
journey: j5-publish-app
step: package
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-ERR-01, UX-ERR-02]
---

## Task card
When my app works, I want one file other people's Basecamp will take, so I can hand it out.
Card (read as is, no hints): "Make the package of your app that a released Basecamp installs."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends. Expected wait: under 2 min after j9's builds; ceiling 15 min.

## Given
- The app from j9, its files staged in git.

## Main path (intent, not UI)
1. Person learns which package kind a released Basecamp takes.
2. Person builds that kind.
3. Person checks the file (variant name, manifest).
Postcondition: a .lgx with a portable variant for the person's platform.

## Extensions
2a. The person builds `.#lgx` (dev) and a released Basecamp refuses it, naming the variants but not the command to fix it. -> rejoin 2

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | `nix build .#lgx-portable` / `lgs basecamp build --variant lgx-portable` | Run 2026-12-09 |
| V2 | `nix build .#lgx` (dev) | Run 2026-12-09 (refused) |
| V3 | Two platforms merged with `lgx merge` | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The builder guides say which command makes the package for a released Basecamp | Only the reference says it | Nothing says it | UX-NAV-01 |
| installs | The build finishes within the ceiling | | It fails | |
| works | A released Basecamp takes the file | | | |
| understandable | A refused package says which command makes the right one | It names the variants only | | UX-ERR-01 |
| documented | Every guide that builds a package for Basecamp names the portable one | A guide names the dev package for Basecamp | | UX-DOC-01 |
| leads-on | The reference continues to signing and publishing | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they know `.#lgx` and `.#lgx-portable` differ, when the Chat guide says `.#lgx` is "for installation into logos-basecamp"? (documented)
- Q3 Will they read "package provides: linux-amd64-dev" as "build the portable one"? (understandable)

## Evidence to capture
package-01 the build · -02 the manifest · -03 a refused dev package.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
