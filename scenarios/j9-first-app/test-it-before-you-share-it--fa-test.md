---
id: j9.fa-test
journey: j9-first-app
step: fa-test
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: builder
rules: [UX-DOC-01]
---

## Task card
When my app runs, I want to click through it and take screenshots at phone and desktop width without using my own screen, so I can check it before sharing.
Card (read as is, no hints): "Get screenshots of your app at a phone width and a desktop width, without it opening on your screen."
Stop rule (effort clock, waits excluded): 20 minutes or 3 dead ends.
Wait clock: an inspector build of Basecamp, expected 10 min, ceiling 30 min (proposed).

## Given
- An installed app; Linux with Nix.

## Main path (intent, not UI)
1. Find how to drive Basecamp off screen.
2. Open the app, set the window to a phone and a desktop width, take screenshots.
3. Optionally film a walkthrough.
Postcondition: screenshots at both widths, taken off the person's screen.

## Extensions
1a. docs.logos.co offers only offscreen integration tests for C++ UI modules (Linux 2026-12-09). -> the public headless kit
2a. The release has no QML inspector: an inspector build is needed.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Headless kit, 0.4.1 inspector build, an installed app, 390 and 1280 | Linux 2026-12-09 (lane L) |
| V2 | Filming | not run |

## Expectations per check
| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | The docs point to a way | Only a third-party kit | No way | UX-DOC-01 |
| works | Screenshots at both widths, off screen | | Can't drive it | |

## Evidence to capture
fa-test-01 the 390 shot · -02 the 1280 shot.

## Change log
- v1 2026-12-09: first draft from the Linux run (lane L).
