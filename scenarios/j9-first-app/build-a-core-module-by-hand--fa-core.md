---
id: j9.fa-core
journey: j9-first-app
step: fa-core
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: builder
rules: [UX-DOC-01, UX-INST-01]
---

## Task card
When I want a backend with no UI, I want to build, package and run a core module the way the docs say, so I know the toolchain works.
Card (read as is, no hints): "Build the docs' example core module and call one of its methods."
Stop rule (effort clock, waits excluded): 30 minutes or 3 dead ends.
Wait clock: the first nix build, expected 5 min, ceiling 20 min (proposed).

## Given
- Linux with Nix (flakes) and the Logos binary cache; docs.logos.co, Build and run a Logos core module.

## Main path (intent, not UI)
1. Start from the guide's template and rename it.
2. Build, inspect (lm) and package (lgx-portable).
3. Install it in a runtime and call a method.
Postcondition: a method call returns the module's answer.

## Extensions
3a. No sudo: the guide's logosctl install needs it; the release tarball runs from any folder (Linux 2026-12-09). -> rejoin 3
3b. The guide's Basecamp part builds Basecamp 0.3.2 from source, not the release. -> logosctl only

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Linux x86_64, builder 0.3.2, logosctl 0.4.0 | Linux 2026-12-09 (lane L) |
| V2 | Windows via WSL2 | Windows 2026-12-09 (lane E) |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| installs | Tools install as the guide says | A workaround (no sudo) | Can't install | UX-INST-01 |
| works | The call returns | | Build or call fails | |
| documented | Guide matches the shipped versions | Marked for an older testnet or Basecamp | | UX-DOC-01 |

## Evidence to capture
fa-core-01 build and call output · -02 the guide's version note.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
