---
id: j0.upgrade-notice
journey: j0-install-basecamp
step: upgrade-notice
branch: Upgrading Basecamp
version: 2
status: reviewed
reviewed: {by: alisher, on: 2026-12-09}
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-INST-02, UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When a new Basecamp release comes out, I want Basecamp to tell me, so I don't keep running an old version without knowing.
Card (read as is, no hints): "You've used Basecamp for a week. Is there a newer version you should
have? If there is, get it." (The run watches whether Basecamp answers; going to the website is a
finding, not a pass.)
Stop rule (effort clock, waits excluded): 5 minutes inside Basecamp with no sign of the new version: findable is block.

## Given
- The previous release installed and opened at least once on this profile; network on, catalog reachable.
- A newer release published at least a day before the run (2026-12-09: 0.4.0, five days after 0.4.1).

## Main path (intent, not UI)
1. Person opens the old Basecamp as usual.
2. Basecamp shows that a newer version exists.
3. Person follows it towards the new version.
Postcondition: the person knows a new version is out and has the way to get it in front of them.

## Extensions
2a. Nothing in Basecamp says so (all three, 2026-12-09; logos-basecamp#319, PR #523): -> end "Stays on the old version without knowing", unless the person hears of it elsewhere and starts again at find-download.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Previous release, newer one out, online | All three runs, 2026-12-09 (0.4.0 vs 0.4.1) |
| V2 | Already on the latest release | 0.4.1 rechecked on Linux and Windows, 2026-12-09 |
| V3 | Offline when Basecamp starts | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | On the first screen after start, or as a notification, Basecamp says a newer version is out | Only in Settings, where the person must go and look | Nothing in Basecamp says so | UX-INST-02 |
| installs | Basecamp offers to get it: download and install, or open the right file's download | It links to a release page; the person downloads by hand | No way to get it from inside Basecamp | UX-INST-02 |
| works | The notice shows within one start after the release is published | It shows late, or only after a manual check | It never shows (five days, 2026-12-09) | UX-INST-02 |
| understandable | The version shows with "latest" or "update available"; V2 says it's up to date; V3 says it couldn't check | The version shows with no word on whether it's the latest | | UX-INST-02, UX-WORD-01 |
| documented | The guide or the release notes say how people hear of new releases | Neither does | | UX-DOC-01 |
| leads-on | The notice leads into the upgrade (a button or a link to the right file) | It leads to a general page where the file must be found | Nothing leads there | UX-FLOW-01 |

## Walkthrough
- Q1 Will they wonder whether there's a newer version? Mostly not, which is why Basecamp must say so. (note only)
- Q2 Will they notice the notice? (findable)
- Q3 Will they link it to upgrading? (understandable)
- Q4 After acting on it, will they see the new version on its way? (understandable, leads-on)

## Platform notes
- linux: record the sidebar label (0.4.0 · Portable) and Settings, Dashboard (Version 0.4.0, Portable build).
- macos: record the sidebar label; Settings wasn't recorded on 2026-12-09.
- windows: also record the tray icon's menu (2026-12-09: Show/Hide and Quit only).

## Evidence to capture
upgrade-notice-01 the home screen after start · -02 Settings with the version · -03 the notice and
where it leads (or the tray menu, if none).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 runs. Matches every recorded verdict.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: the stop rule counts active effort only; waits follow the three clocks (README). Approved by alisher.
