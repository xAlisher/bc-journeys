---
id: j6.add-install
journey: j6-find-community-apps
step: add-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-INST-01, UX-FLOW-01]
---

## Task card
When I trust a repository, I want to add it and install from it in one go, so it's as easy as the catalog.
Card (read as is, no hints): "Add the repository and install one of its apps."
Stop rule (effort clock, waits excluded): 5 minutes of effort; install wait ceiling 5 min.

## Given
- A repository URL.

## Main path (intent, not UI)
1. Person adds the repository.
2. Its apps show up.
3. Person installs one and opens it.

## Extensions
None seen yet.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | URL pasted in Settings | Runs 2026-12-09 (Linux, macOS) |
| V2 | One link | Not available in 0.4.1 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|-------|
| V1 | must | must | must |
| V2 | must | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | One link does it | Several screens |  | UX-FLOW-01 |
| installs | One confirmation | 'Install anyway' | Fails | UX-INST-01 |

## Walkthrough
- None yet.

## Evidence to capture
add-install-01 repositories · -02 apps listed · -03 installed app open.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
