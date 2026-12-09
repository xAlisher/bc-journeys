---
id: j0.welcome
journey: j0-install-basecamp
step: welcome
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: newcomer
rules: [UX-WORD-01, UX-DOC-01, UX-FLOW-01]
---

## Task card
When Basecamp opens for the first time and asks how to start, I want to know what each choice does, so I can pick one without worrying I picked wrong.
Card (read as is, no hints): "Basecamp is open for the first time. Get past the first screen. Before you click, say which choice you'd pick and why."
Stop rule (effort clock, waits excluded): 2 minutes (proposed) or 1 dead end, counting the time spent deciding. No guide: hitting it makes understandable at least friction.

## Given
- first-launch's postcondition: a Basecamp window on a fresh profile (no earlier Basecamp data for this user). Network on.

## Main path (intent, not UI)
1. Person reads the first screen and sees two ways to start.
2. Person picks the quick one (Let's go).
3. Basecamp finishes its setup and shows the home screen.
Postcondition: onboarding marked done for this profile; the home screen shows (home-screen).

## Extensions
1a. A profile from an earlier release exists: the screen is skipped and the old download source is kept (guide). -> rejoin home-screen
2a. Person picks Advanced setup. -> branch **Advanced setup** (welcome-advanced), rejoin home-screen

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, Let's go | Linux, macOS, Windows, 2026-12-09 (0.4.1) |
| V2 | Fresh profile, Advanced setup | Linux, macOS, Windows, 2026-12-09 (see welcome-advanced) |
| V3 | Profile from an earlier release | Guide; not run on this step |
| V4 | Offline at first start | Not run |

## Coverage matrix
|    | Linux | macOS | Windows |
|----|-------|-------|---------|
| V1 | must | must | must |
| V2 | must | must | must |
| V3 | rotate | rotate | rotate |
| V4 | rotate | rotate | rotate |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Both choices are on the first screen, the quick one marked as the default | A choice is hidden behind a menu or a scroll | No way past the screen | UX-FLOW-01 |
| installs | Nothing else to install or sign up for before choosing | An account, key or extra download is asked for first | | |
| works | Each choice does what it says; the quick one reaches the home screen within 10 s (proposed) | It takes longer, with progress shown | It never reaches the home screen | UX-FLOW-01 |
| understandable | Each choice says in a line what it does and what it sets up on this computer (a storage node, network use) | The choices are named only (Let's go, Advanced setup), or the quick one starts something unsaid | | UX-WORD-01 |
| documented | The guide shows this screen and what each choice sets up | The guide doesn't mention it, or describes other choices | | UX-DOC-01 |
| leads-on | The quick choice lands on the home screen | More setup comes before the home screen | Stuck on this screen | UX-FLOW-01 |

## Walkthrough
- Q1 Will they expect a choice before they can use Basecamp? (no: first-launch leads-on)
- Q2 Will they see both choices and which one is the default? (findable)
- Q3 Will they know what Let's go sets up, and when Advanced setup is worth it? (understandable)
- Q4 After Let's go, will they see Basecamp is ready? (understandable, leads-on)

## Platform notes
- linux, macos, windows: the same screen in 0.4.1 ('Welcome to Basecamp,' with a trailing comma, 'Let's get you set up,
  it'll only take a moment.'). Record what Let's go saved: the profile's package_downloader repositories.json
  (`downloadSource`: any) and whether a storage node started (2026-12-09: yes, on all three).
- windows: record any Firewall prompt at this moment (first-launch 2b); on 2026-12-09 the basecamp-041 snapshot had met it before.

## Evidence to capture
welcome-01 the screen as it first shows · -02 what shows after Let's go (the home screen) · -03 any system prompt.

## Change log
- v1 2026-12-09: first draft, split out of first-launch (decided by Alisher); from the 2026-12-09 runs of 0.4.1 on Linux, macOS and Windows with fresh profiles.
