---
id: j9.fa-cpp
journey: j9-first-app
step: fa-cpp
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: builder
rules: [UX-DOC-01, UX-FLOW-01]
---

## Task card
When my app needs C++ logic behind its UI, I want to follow the C++ UI module guide and see my view call my backend, so I can build on it.
Card (read as is, no hints): "Build the docs' calculator with a C++ backend and add two numbers in it."
Stop rule (effort clock, waits excluded): 45 minutes or 3 dead ends.
Wait clock: builds and the first nix run, expected 5 min, ceiling 20 min (proposed).

## Given
- Linux with Nix and the Logos binary cache; the prerequisite guide Wrap a C library as a Logos module done first.

## Main path (intent, not UI)
1. Build the calc core module from the prerequisite guide.
2. Create the UI module from the ui-qml-backend template and copy the guide's files.
3. Run it (nix run) and use it; optionally run the integration test.
4. Get it into Basecamp.
Postcondition: the view shows results from the backend, in Basecamp.

## Extensions
3a. The title is invisible: white text on the standalone app's white window (Linux 2026-12-09).
4a. The guide has no Basecamp step. -> end in logos-standalone-app

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Linux x86_64, builder 0.3.2, logos-standalone-app | Linux 2026-12-09 (lane L) |
| V2 | Windows | Windows 2026-12-09: no Windows steps in the guide |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The view calls the backend and shows results | | Build or run fails | |
| understandable | The copied view is readable | Labels invisible or faint | | |
| leads-on | The guide ends in Basecamp | Ends in the standalone app | | UX-FLOW-01 |

## Evidence to capture
fa-cpp-01 the running view · -02 a result · -03 the test output.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
