---
id: j9.fa-load
journey: j9-first-app
step: fa-load
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-ERR-01, UX-ERR-02, UX-DOC-01]
---

## Task card
When my app is built, I want to install it in the Basecamp people use, so I test what they will get.
Card (read as is, no hints): "Install your app in the released Basecamp from the file you built."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends. Expected wait: under 10 s; ceiling 1 min.

## Given
- A released Basecamp 0.4.1 running. A built .lgx in the Downloads folder.

## Main path (intent, not UI)
1. Person opens the package manager's local install.
2. Person picks the .lgx and confirms.
3. The app appears in the sidebar.
Postcondition: the app is installed in the released Basecamp.

## Extensions
1a. The person built `.#lgx` (dev): install fails with "Package does not contain variant for platform: linux-x86_64 (package provides: linux-amd64-dev)". 1a1 rebuild `.#lgx-portable`. -> rejoin 1
2a. The confirmation says "Its dependencies could not be determined, so other packages may be installed as well", for a package with none (and for one with two, which then installed none). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | QML-only app, portable package | Run 2026-12-09 |
| V2 | App with core dependencies, portable package | Run 2026-12-09 |
| V3 | Dev package into a released Basecamp | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |
| V3 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The local install is one click from the package manager | | | UX-NAV-01 |
| installs | One confirmation installs it | | It can't install | UX-INST-01 |
| works | The app appears in the sidebar | | | |
| understandable | The confirmation says what will be installed; a refusal names the fix | Vague or untrue wording | | UX-ERR-01, UX-ERR-02 |
| documented | The guide's steps match the screens | | | UX-DOC-01 |
| leads-on | The new sidebar entry is visible right away | | | UX-FLOW-01 |

## Walkthrough
- Q3 Will they trust "dependencies could not be determined, so other packages may be installed" for an app with none? (understandable)
- Q4 The sidebar gets a new entry with the template's placeholder icon: will they see it? (leads-on)

## Evidence to capture
fa-load-01 file picker · -02 confirmation · -03 sidebar after install · -04 a refused dev package.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
