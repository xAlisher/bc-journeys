---
id: j2.install-over-storage
journey: j2-store-share
step: install-over-storage
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-INST-01, UX-STAT-01, UX-WORD-01, UX-FLOW-01]
---

## Task card
When Storage runs, I want apps I install to come over Logos Storage, so I don't depend on GitHub.
Card (read as is, no hints): "Storage is running. Install an app from Applications and find out where it came from."
Stop rule (effort clock, waits excluded): 10 minutes or 3 dead ends without the guide.
Wait clock: a 15 MB package over Storage, expected 30 s, ceiling 3 min (proposed).

## Given
- storage-start's postcondition. The app's catalog entry carries a Storage link for this network.

## Main path (intent, not UI)
1. Person installs a catalog app whose package has a Storage link.
2. The package comes over Storage, and the person can see that it did.
Postcondition: the app is installed; its source is visible.

## Extensions
1a. Windows 0.4.1: Applications never loads its catalog (logos-package-downloader#61): nothing can be installed. -> end
2a. The package has no Storage link (61 of 75 packages, 2026-12-08): it comes from GitHub, and nothing says so. -> done

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | A package with a logos.test Storage link (Metrics) | Linux 2026-12-08 |
| V2 | A package without one | Linux 2026-12-08 |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must (blocked by #61) |
| V2 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Installing from Applications is all it takes | | Applications offers nothing to install | UX-FLOW-01 |
| installs | The package installs from the catalog | | Nothing installs | UX-INST-01 |
| works | Packages with a Storage link come over Storage within the ceiling | Most packages fall back to GitHub | No package comes over Storage | UX-STAT-01 |
| understandable | The install shows where the package came from | Nothing shows the source | | UX-WORD-01 |
| documented | The docs say which packages come over Storage | | | UX-DOC-01 |
| leads-on | The installed app opens | | | UX-FLOW-01 |

## Platform notes
- windows: on 0.4.1 a catalog CID fetched in the Storage app (openmetrics_ui, 14 MB) shows the node can download catalog content; the installer itself never gets that far.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E). Wait thresholds are proposed.
