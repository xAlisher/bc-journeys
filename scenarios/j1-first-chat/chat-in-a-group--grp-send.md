---
id: j1.grp-send
journey: j1-first-chat
step: grp-send
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-STAT-01, UX-ERR-01]
---

## Task card
When we're in a group, I want to write to everyone at once, so each member gets it.
Card (read as is, no hints): "Say hello to the group, and reply from your friend's side."
Stop rule (effort clock, waits excluded): 3 minutes of effort; delivery wait ceiling 1 min.

## Given
- Both members joined (grp-invite). V2: one member still without a membership.

## Main path (intent, not UI)
1. Person writes and sends.
2. Every member gets it.
3. The sender can tell it arrived.

## Extensions
2a. The sender has no membership yet: the message is dropped, the bubble shows a tick. -> end (lost)

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Both with membership | Run 2026-12-09 (Linux) |
| V2 | Sender without membership | Run 2026-12-09 (Linux) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| works | Every member gets it within a minute | Some messages lost | None arrive |  |
| understandable | Sent and delivered are told apart |  | A lost message looks sent | UX-STAT-01, UX-ERR-01 |
| documented | Prerequisites match | Out-of-date prerequisite |  | UX-DOC-01 |

## Walkthrough
- Q1 Will they think a ticked message was delivered? (understandable)

## Evidence to capture
grp-send-01 sender · -02 receiver · -03 a dropped message on both sides.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
