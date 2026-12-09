---
id: j9.fa-scaffold
journey: j9-first-app
step: fa-scaffold
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-STAT-01, UX-WORD-01]
---

## Task card
When I've picked Scaffold, I want to create a module and see it in Basecamp, so I know the loop works.
Card (read as is, no hints): "Create a module from the guide's template, build it, and open it in a Basecamp started by Scaffold."
Stop rule (effort clock, waits excluded): 15 minutes or 3 dead ends (proposed). Expected wait: `lgs basecamp setup` 5 to 30 min
(the guide says "a long time"; proposed), install and launch under 2 min; ceiling 60 min.

## Given
- j8 done. An empty folder. Note whether the Logos binary cache is configured.

## Main path (intent, not UI)
1. Person creates the module from the template, names it, stages it in git.
2. Person runs `lgs init` and `lgs basecamp setup`, and waits.
3. Person captures, builds and installs the module (`modules`, `install`, `doctor`).
4. Person launches a profile and opens the module from the sidebar.
Postcondition: the module opens in a Basecamp that Scaffold started.

## Extensions
2a. Setup builds Basecamp 0.3.0 from source; the launched window says "0.3.0 · Dev" (2026-12-09). Nothing at setup or launch
   says this isn't the release the person installed in j8. -> rejoin 3 (the loop works on 0.3.0)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | `ui-qml` template, logos-module-builder 0.3.0, as the guide says | Run 2026-12-09 |
| V2 | The newest template (logos-module-builder 0.4.0) | Not run |
| V3 | Two profiles, alice and bob | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Each command is in the guide in order | | | UX-FLOW-01 |
| installs | Setup and install finish within the ceiling, with progress shown | Past the ceiling, or no progress | They fail | UX-STAT-01 |
| works | The module opens from the sidebar of the launched Basecamp | Only after a workaround | It never opens | |
| understandable | The person knows which Basecamp release they are testing on | They test on an older release without being told | | UX-WORD-01 |
| documented | The guide is marked for the current Scaffold, builder and Basecamp | Marked for older ones but still works | Its steps fail | UX-DOC-01 |
| leads-on | The guide says how to test on the released Basecamp | | | UX-FLOW-01 |

## Walkthrough
- Q2 Will they notice "0.3.0 · Dev" in the corner of the window? (understandable)
- Q4 Will they see the module worked? (the sidebar entry opens the template's text and button)

## Evidence to capture
fa-scaffold-01 setup time and memory · -02 doctor Ready · -03 the launched window with its version · -04 the module open.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
