---
id: j6.remove-repo
journey: j6-find-community-apps
step: remove-repo
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-ERR-02, UX-STAT-01]
---

## Task card
When I no longer want a repository, I want to remove it and decide about its apps, so nothing confusing stays.
Card (read as is, no hints): "Remove the repository you added."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- add-install done.

## Main path (intent, not UI)
1. Person removes the repository.
2. Basecamp asks about its apps.
3. The app list makes sense.

## Extensions
1a. Removed with no confirmation; its apps stay and show as '?' tiles with Install. -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | One app installed from it | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Repository and chosen apps go | Apps left behind |  |  |
| understandable | The app list stays true | '?' tiles with Install |  | UX-STAT-01 |

## Walkthrough
- None yet.

## Evidence to capture
remove-repo-01 confirmation (if any) · -02 Installed after.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
