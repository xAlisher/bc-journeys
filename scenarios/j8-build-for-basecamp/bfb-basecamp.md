---
id: j8.bfb-basecamp
journey: j8-build-for-basecamp
step: bfb-basecamp
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
rules: [UX-DOC-01, UX-INST-01]
---

## Task card
When I start building, I want the current Basecamp on my computer, so I have somewhere to run my app.
Card (read as is, no hints): "Install the current Basecamp release the way the docs say, and open it."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends. Expected wait: download about 10 s on a fast line (116 MB), first start about 20 s; ceiling 5 min.

## Given
- No Basecamp for this user. A terminal. The install guide on docs.logos.co.
- The full newcomer route is j0; this step checks it from a builder's side (terminal, checksum, own folder).

## Main path (intent, not UI)
1. Person downloads the release file and SHA256SUMS.txt.
2. Person checks the file and makes it executable.
3. Person starts Basecamp and gets past the welcome screen.
Postcondition: a released Basecamp runs and shows its version.

## Extensions
None seen on 2026-12-09 (Linux). The j0 extensions apply.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Release AppImage from the latest-release link, terminal start | Run 2026-12-09 |
| V2 | Build from source with Nix (the guide's second method) | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The guide is linked from the builder pages | Only from the user section | | UX-NAV-01 |
| installs | Download, checksum and start work as written | Extra steps the guide doesn't name | It won't install on a supported system | UX-INST-01 |
| works | Basecamp starts and shows its version | Starts after a workaround | Never starts | UX-INST-01 |
| understandable | The welcome and home screens say what to do next | | | UX-WORD-01 |
| documented | The guide is marked for the release that installs | Marked for an older release | Its steps fail | UX-DOC-01 |
| leads-on | The builder guide says how to use this Basecamp with a module | | | UX-FLOW-01 |

## Walkthrough
- Q1-Q4 as in j0 install-app and first-launch; a builder will try the terminal route first.

## Evidence to capture
bfb-basecamp-01 checksum OK · -02 welcome · -03 home with the version in the sidebar.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run.
