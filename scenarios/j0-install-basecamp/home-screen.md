---
id: j0.home-screen
journey: j0-install-basecamp
step: home-screen
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-WORD-01, UX-NAV-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When Basecamp has finished setting up, I want its first screen to tell me what it's for and what to try first, so I don't sit looking at it wondering what now.
Card (read as is, no hints): "Basecamp is set up. Without help, say in one sentence what Basecamp is for, then do the first thing it suggests."
Stop rule (effort clock, waits excluded): 2 minutes (proposed) or 2 dead ends. No guide: hitting it makes understandable at least friction.

## Given
- welcome (or welcome-advanced) done on a fresh profile; network on.

## Main path (intent, not UI)
1. Person looks at the home screen.
2. Person can say what Basecamp is for.
3. Person sees the first thing to do and does it.
Postcondition: the person is on a screen where the next journey starts (finding and installing an app).

## Extensions
3a. Windows: the first action, Discover Applications, shows "Couldn't reach the repositories" and never loads the catalog (logos-package-downloader#61). -> end "Can't install any app on Windows"
3b. The download source is Logos Storage alone: Discover Applications lists 11 of 25 apps (welcome-advanced 2b). -> continue, with fewer apps

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | After Let's go | Linux, macOS, Windows, 2026-12-09 |
| V2 | After Advanced setup | Linux, macOS, Windows, 2026-12-09 |
| V3 | Narrow window (phone width 390) | Not run |
| V4 | Offline | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | rotate | rotate | rotate |
| V3 | rotate | rotate | rotate |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The first action is on the home screen, without scrolling or a menu | It's only in the sidebar's icons | No first action anywhere | UX-NAV-01 |
| installs | Nothing more to install to use the home screen | | | |
| works | Its tiles and search open what they name | A tile opens the wrong thing | A tile does nothing | UX-NAV-01 |
| understandable | A line says what Basecamp is for, and one action is marked as the place to start | Only a greeting and equal tiles; the person must guess | | UX-WORD-01 |
| documented | The guide names the home screen and what to do next | It doesn't | | UX-DOC-01 |
| leads-on | The first action leads into finding and installing an app | It leads to a page with no next step | It leads to a dead end (no app can be installed) | UX-FLOW-01 |

## Walkthrough
- Q1 Will they expect a home screen after setup? (no: welcome leads-on)
- Q2 Will they notice where to start? (findable)
- Q3 Will they link "Discover Applications" and "Manage Packages" to what they came for? (understandable)
- Q4 After the first click, will they see apps they can install? (leads-on)

## Platform notes
- all: the same screen in 0.4.1: 'Welcome to Basecamp' with an ALPHA tag, a search field (Ctrl+K, macOS ⌘K), two tiles,
  sidebar icons without labels until hovered, and '0.4.1 · Portable' at the bottom.
- windows: record whether Discover Applications loads the catalog (2026-12-09: "Couldn't reach the repositories").

## Evidence to capture
home-screen-01 the home screen · -02 the screen after the first action · -03 any error.

## Change log
- v1 2026-12-09: first draft, split out of first-launch (decided by Alisher); from the 2026-12-09 runs of 0.4.1 on Linux, macOS and Windows with fresh profiles.
