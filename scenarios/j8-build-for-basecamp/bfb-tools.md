---
id: j8.bfb-tools
journey: j8-build-for-basecamp
step: bfb-tools
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-STAT-01, UX-WORD-01]
---

## Task card
When I have picked Logos Scaffold, I want its tools installed, so I can create my first module.
Card (read as is, no hints): "Install the tools the Scaffold guide asks for, and check they answer."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends. Expected wait: `cargo install` about 30 s to 3 min (proposed); ceiling 15 min.

## Given
- Nix with flakes, git, Rust 1.81+ with cargo (the guide's prerequisites).
- Note whether the Logos binary cache (cache.nix.logos.co) is configured: it changes every later wait.

## Main path (intent, not UI)
1. Person checks the prerequisites.
2. Person installs Logos Scaffold the way the guide says (pinned commit, or the crates.io release).
3. Person confirms `lgs --version`.
Postcondition: `lgs` and `logos-scaffold` answer; nothing else on PATH changed.

## Extensions
2a. The guide pins Scaffold 0.4.0 (commit d4b15ff) and says it supports Basecamp 0.3.0 only, while Basecamp 0.4.1 is current and Scaffold 0.5.0 is on crates.io; Scaffold 0.5.0 still pins Basecamp 0.3.0 (2026-12-09). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | `cargo install --locked --git ... --rev d4b15ff` (the guide's command) | Run 2026-12-09 |
| V2 | `cargo install logos-scaffold` (crates.io, newest) | The guide allows it; not run |
| V3 | No Logos binary cache configured | Not run (the test machine has it) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |
| V3 | must | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The guide's Step 1 has the install command | | No install command anywhere | UX-NAV-01 |
| installs | The command finishes within the ceiling | Past the ceiling, or extra steps | It fails | UX-STAT-01 |
| works | `lgs --version` answers | | | |
| understandable | The guide says which Basecamp release the tools build for and why | It names a Basecamp release older than the current one without saying what that means for the builder | | UX-WORD-01 |
| documented | The guide is marked for the current Scaffold and Basecamp | Marked for older ones | Its command fails | UX-DOC-01 |
| leads-on | The guide continues to creating a module | | | UX-FLOW-01 |

## Walkthrough
- Q1 Will they install from the pinned commit or crates.io? (both offered)
- Q3 Will they understand "supports Basecamp 0.3.0 only" when they just installed 0.4.1? (understandable)
- Q4 `lgs --version` prints 0.4.0: will they know it's the right one? (understandable)

## Evidence to capture
bfb-tools-01 install output and time · -02 `lgs --version` · -03 the guide's version note.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
