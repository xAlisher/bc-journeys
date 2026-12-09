---
id: j6.repo-updates
journey: j6-find-community-apps
step: repo-updates
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-STAT-01]
---

## Task card
When a repository's app has a new version, I want to know and update, so I stay current.
Card (read as is, no hints): "Update the app you installed from the repository."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- An app installed from the repository with a newer version out.

## Main path (intent, not UI)
1. Person sees an update.
2. Person updates.

## Extensions
2a. The app's backend module stays on the old version: it has its own Upgrade (Linux 2026-12-09, swap 0.4.6 to 0.5.0). -> upgrade it too, rejoin done

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Newer version out | Linux 2026-12-09 (lane L): older swap 0.4.6 installed as files, 0.5.0 in the added repository |
| V2 | The publisher releases while Basecamp runs | not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Basecamp says an update is out where the person looks (Welcome, the app) | Only a badge in Package Manager | Nothing says so | UX-STAT-01 |
| works | Updates install, app and its backend together | Each package needs its own Upgrade | Update fails |  |

## Walkthrough
- None yet.

## Evidence to capture
repo-updates-01 badge · -02 after.

## Change log
- v1 2026-12-09: V1 run on Linux, extension 2a and the findable expectation added (lane L, wave 3).
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
