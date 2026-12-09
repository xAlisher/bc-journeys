---
id: j14.as-add-repo
journey: j14-atomic-swap
step: as-add-repo
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-FLOW-01, UX-WORD-01]
---

## Task card
Card (read as is, no hints): "Add the swap app's catalogue, as the docs say."
Stop rule (effort clock, waits excluded): 10 minutes of effort.

## Main path (intent, not UI)
1. Person follows the docs to the repository setting.
2. Adds the catalogue URL.

## Variants
| ID | Variant | Grounding |
|---|---|---|
| V1 | Fresh profile, new wallet, test network | Run 2026-12-09 |

## Expectations per check
Checks not listed follow the journey defaults (pass when it does what the card asks, with no extra steps).

| Check | Friction when (seen in the run) |
|---|---|

## Walkthrough
- 2026-12-09 Linux: Package Manager › Manage Repositories opens Settings › Package Repositories. The URL from the docs, then Add, lists 'ETH ↔ LEZ Atomic Swaps' with no restart. The URL stays in the field after adding.

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
