---
id: j14.as-install
journey: j14-atomic-swap
step: as-install
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Install the swap app."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person finds the app in Package Manager.
2. Installs it.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|
| understandable | The dialog shows four 'its repository doesn't provide' notices and raw module ids, with no plain summary. |

## Walkthrough
- 2026-12-09 Linux: Searching 'swap' shows the module and the app at 0.5.0, as in the docs. Installs swap 0.5.0 with rln_lez_module 6.3.0, membership_allocation_client_module 0.3.3, rln_module 0.20.0 and delivery_module 0.4.0 from the default catalog; 45 s; the 'SW' tile appears without a restart.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
