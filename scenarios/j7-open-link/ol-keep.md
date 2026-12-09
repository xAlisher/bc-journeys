---
id: j7.ol-keep
journey: j7-open-link
step: ol-keep
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-STAT-01]
---

## Task card
When I click a Load app link right after installing Basecamp, I want the first launch to take me to that app, so I don't have to click again.
Card (read as is, no hints): "You just installed Basecamp. Open Storage from logos.co/basecamp."
Stop rule (effort clock, waits excluded): 5 minutes or 3 dead ends.
Wait clock: Basecamp's first launch, expected 30 s, ceiling 2 min (proposed).

## Given
- A computer with no Basecamp; the installer from the release page; the browser on logos.co/basecamp.

## Main path (intent, not UI)
1. Install Basecamp, without starting it from the installer.
2. Click an app's Load app link.
3. Start Basecamp and finish onboarding.
Postcondition: Basecamp shows the app (or the offer to install it) without a second click.

## Extensions
2a. The link does nothing: the installer didn't register basecamp:// (Windows 0.4.1, 2026-12-09; Linux AppImage the same). -> 3, then the link is lost
3a. The first launch's window stays behind other windows until clicked in the taskbar (Windows, 2026-12-09). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Installer's "Run Logos Basecamp" unticked, link clicked before the first launch | Windows 2026-12-09 |
| V2 | Link clicked after the first launch | Windows 2026-12-09 (registry only) |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The first launch opens the linked app | The link is lost and must be clicked again | The link never works | UX-FLOW-01 |
| understandable | Basecamp says what happened to the link | Nothing mentions the link | | UX-STAT-01 |

## Evidence to capture
ol-keep-01 the installer's finish page · -02 the page after the click · -03 the first launch's screen.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E).
