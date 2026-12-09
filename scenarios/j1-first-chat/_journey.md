---
id: j1
journey: j1-first-chat
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
level: user goal
---

# j1 Chat with someone

**Goal (job story).** When Basecamp is installed, I want to talk privately with someone, one to one or in a group, so I can use it for something real without an account or tokens.

**Persona.** `non-technical`: uses chat apps every day, no terminal, no tokens. **Trigger.** Basecamp is installed (j0) and the person wants to message someone.

**Success guarantee.** A message the person writes arrives at the other person (or every group member), and the person can tell it arrived.

**Minimal guarantee.** A message that can't be sent says so and is kept to send later; nothing looks sent that wasn't.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | First launch, know what to do next | [orientation](orientation.md) |
| 2 | Get a messaging membership (automatic) | not drafted yet |
| 3 | Find someone to talk to | not drafted yet |
| 4 | Send a first chat message | not drafted yet |
| 5 | Keep a conversation going after a restart | not drafted yet |

## Extensions (the branches in journeys.yaml)

2a. *Free membership granted?* No -> branch **If the free membership fails**: see it failed (rln-fail-notice), try again ([rln-fail-retry](if-the-free-membership-fails--rln-fail-retry.md)), fund the payer, register.
3a. *Talking to one person?* A group -> branch **Chat in a group**: [grp-create](chat-in-a-group--grp-create.md), [grp-invite](chat-in-a-group--grp-invite.md), [grp-send](chat-in-a-group--grp-send.md). -> rejoin 5
4a. *Hide who's sending?* Mix network -> branch **Hide who's sending**: [mix-start](hide-whos-sending--mix-start.md), [mix-pool](hide-whos-sending--mix-pool.md), [mix-send](hide-whos-sending--mix-send.md). -> rejoin 5

Only the steps run on 2026-12-09 (Linux, lane A) have scenario files so far; the rest keep their journeys.yaml records.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
