---
id: j1.grp-invite
journey: j1-first-chat
step: grp-invite
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-DOC-01]
---

## Task card
When my group exists, I want to invite people by their address, so they join it.
Card (read as is, no hints): "Invite your friend to the group. Their address is in the note you were given."
Stop rule (effort clock, waits excluded): 5 minutes of effort; the join wait (about 2 min) excluded, ceiling 10 min.

## Given
- A group from grp-create. A second person with Chat and a membership, whose address the tester has.

## Main path (intent, not UI)
1. Person opens Add members.
2. Person pastes the address and confirms.
3. The invitee joins; the roster shows them.

## Extensions
1a. The 'Adding members' explainer: it takes about 2 min; adding more fails until then. -> rejoin 2
3a. The invitee restarted and lost the group: 3a1 re-add. -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Invitee with membership | Run 2026-12-09 (Linux) |
| V2 | Invitee after a restart (re-add) | Run 2026-12-09 (Linux) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Add members is on the group |  |  |  |
| works | The invitee joins within the documented time | Slower than documented | Never joins |  |
| understandable | Waiting to join is shown |  |  | UX-STAT-01 |
| documented | Guide names match | A button or time differs |  | UX-DOC-01 |

## Walkthrough
- Q1 Will they wait 2 min rather than invite again? (understandable)

## Evidence to capture
grp-invite-01 explainer · -02 dialog · -03 Waiting to join · -04 invitee's view · -05 roster.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
