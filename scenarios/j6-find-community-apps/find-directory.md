---
id: j6.find-directory
journey: j6-find-community-apps
step: find-directory
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-DOC-01]
---

## Task card
When I want more apps than the catalog has, I want to find a community directory, so I see what others vouch for.
Card (read as is, no hints): "Find more Basecamp apps than the official catalog has."
Stop rule (effort clock, waits excluded): 5 minutes of effort.

## Given
- Basecamp 0.4.1, default catalog.

## Main path (intent, not UI)
1. Person looks for other app sources.
2. Person reaches a directory with a repository URL.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | From Basecamp | Run 2026-12-09 |
| V2 | From a web search | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Basecamp points to directories | Only outside Basecamp |  | UX-FLOW-01 |
| documented | Docs explain repositories | Only in passing |  | UX-DOC-01 |

## Walkthrough
- None yet.

## Evidence to capture
find-directory-01 directory page.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
