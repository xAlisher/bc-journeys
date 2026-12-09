---
id: j7.ol-start-app
journey: j7-open-link
step: ol-start-app
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01]
---

## Task card
When I click a Load app link for an app I already have, I want Basecamp to show me that app, so I can use it straight away.
Card (read as is, no hints): "Open Storage from logos.co/basecamp."
Stop rule (effort clock, waits excluded): 2 minutes.
Wait clock: from click to the app on screen, expected 5 s running, 15 s cold, ceiling 30 s (proposed).

## Given
- Basecamp installed and launched once; the app installed (on Windows 0.4.1 from a downloaded file, see the journey's 1a).

## Main path (intent, not UI)
1. Click the app's Load app link and accept the browser's prompt.
2. See the app in Basecamp.
Postcondition: Basecamp is in front, on the app's tab.

## Extensions
2a. Basecamp was running: it switches to the app's tab but its window stays behind the browser (Windows, 2026-12-09). -> rejoin 2 after a taskbar click

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Basecamp closed (cold start) | Windows 2026-12-09, about 12 s |
| V2 | Basecamp running | Windows 2026-12-09 |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | The app is on screen within the ceiling | Shown but behind other windows | It doesn't open | UX-FLOW-01 |

## Evidence to capture
ol-start-app-01 the screen right after the click, running and cold.

## Change log
- v1 2026-12-09: first draft from the Windows run (lane E).
