---
id: j1.grp-create
journey: j1-first-chat
step: grp-create
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-NAV-01, UX-WORD-01]
---

## Task card
When I want to talk to several people, I want to create a named group, so we share one conversation.
Card (read as is, no hints): "Create a group chat called 'w1a group'."
Stop rule (effort clock, waits excluded): 3 minutes or 2 dead ends.

## Given
- Chat 0.4.0 installed and open. The messaging membership may still be on its way.

## Main path (intent, not UI)
1. Person starts a new chat and picks Group.
2. Person names it (and optionally describes it).
3. The group appears in the chat list.

## Extensions
1a. Created before the membership: sync sends fail silently (log only). -> rejoin 3

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Membership not yet granted | Run 2026-12-09 (Linux) |
| V2 | Membership granted | Not run |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |
| V2 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Group is in New chat |  |  | UX-NAV-01 |
| works | The group appears |  | Creation fails |  |
| understandable | The dialog says what can't change later |  |  | UX-WORD-01 |
| documented | Guide step 3 matches | Names differ |  | UX-DOC-01 |

## Walkthrough
- Q1 Will they find Group under New chat? (findable)

## Evidence to capture
grp-create-01 New chat menu · -02 dialog · -03 group created.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
