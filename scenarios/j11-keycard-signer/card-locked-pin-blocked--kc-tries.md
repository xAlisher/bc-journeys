---
id: j11.kc-tries
journey: j11-keycard-signer
step: kc-tries
branch: "Card locked: PIN blocked"
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
rules: [UX-ERR-01, UX-WORD-01]
---

## Step
See that the PIN is blocked and how many PUK tries are left.

## Status
Not run on 2026-12-09 (macOS): the run stopped one wrong PIN in, before the card would block, by design.
Seen on the way: a wrong PIN says "Wrong PIN: 2 tries left" (Signer) and "Add accounts: wrong PIN: 2 tries left"
(Keycard); the count is right and the field clears (Signer) or keeps the dots (Keycard).

## To draft from the first run that blocks a card
Task card, Given (a card with 0 PIN tries), main path, the PUK tries shown, the new-PIN flow, expectations per check.

## Change log
- v1 2026-12-09: placeholder from the 2026-12-09 macOS run (wave 1, lane k-mac); not run.
