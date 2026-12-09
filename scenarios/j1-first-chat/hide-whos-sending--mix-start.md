---
id: j1.mix-start
journey: j1-first-chat
step: mix-start
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: non-technical
rules: [UX-INST-01, UX-DOC-01]
---

## Task card
When I don't want others to see I sent a message, I want to start Chat over the mix network, so my messages hide their sender.
Card (read as is, no hints): "Start Chat so that messages you send don't show who sent them."
Stop rule (effort clock, waits excluded): 15 minutes of effort; build waits excluded, ceiling 1 h.

## Given
- Basecamp 0.4.1 with Chat. The docs page 'Send anonymised messages over the mix network'.

## Main path (intent, not UI)
1. Person finds how to use the mix network.
2. Person starts the mix-enabled Chat.
3. It connects to the mix fleet.

## Extensions
1a. Basecamp has no option: the docs page builds a separate Chat with nix run. -> rejoin 2
2a. nix run fails: the pinned logos-chat commit is gone. -> end

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Docs page as written (nix run) | Run 2026-12-09 (Linux) |

## Coverage matrix
|    | Linux | macOS |
|----|-------|-------|
| V1 | must | must |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Pass when | Friction when | Block when | Rules |
|---|---|---|---|---|
| findable | Chat or Basecamp offers it | Only a docs page | Nowhere | UX-FLOW-01 |
| installs | Installs from the catalog | A documented build | The build fails | UX-INST-01 |
| documented | The page matches the current testnet | Written for an older testnet |  | UX-DOC-01 |
| leads-on | Connected to the fleet |  | Can't continue |  |

## Walkthrough
- Q1 Will a non-technical person run nix? (findable)

## Evidence to capture
mix-start-01 docs page · -02 build error (text).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
