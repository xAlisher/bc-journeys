---
id: j6.trust-repo
journey: j6-find-community-apps
step: trust-repo
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-WORD-01]
---

## Task card
Before adding a repository, I want to see who runs it and what's signed, so I decide whether to trust it.
Card (read as is, no hints): "Decide whether to trust this repository before adding it."
Stop rule (effort clock, waits excluded): 3 minutes of effort.

## Given
- A repository URL from find-directory.

## Main path (intent, not UI)
1. Person sees owner and signer info.
2. Person decides.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | A community repository | Run 2026-12-09 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Shown before adding | Only in each install dialog | Nowhere |  |
| understandable | Plain words |  |  | UX-WORD-01 |

## Walkthrough
- None yet.

## Evidence to capture
trust-repo-01 repository card · -02 install dialog signer.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
