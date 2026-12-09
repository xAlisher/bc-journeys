---
id: j11
journey: j11-keycard-signer
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j11 Set up Keycard as your signer

**Goal (job story).** When I have a Keycard and a reader, I want my wallet keys on the card, so apps can ask
for a signature but nothing is signed until I approve it and enter the card's PIN.

**Persona.** `non-technical`. **Trigger.** The person has a new (or reused) Keycard and a smart-card reader
plugged into the computer, and wants to use it with Basecamp apps.

**Success guarantee.** The card holds a wallet the person has a written recovery phrase for; its accounts
show in the Keycard app and in the Signer; a request from an app is shown in the Signer and signed on the
card only after the PIN.

**Minimal guarantee.** Whatever fails, keys never leave the card, the card is never blocked without the
person being told how many tries are left, and nothing is signed without the PIN.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Install Keycard and the Signer | [kc-install](kc-install.md) |
| 2 | Connect the card in a reader | [kc-connect](kc-connect.md) |
| 3 | Get the card ready: PIN, PUK, pairing, recovery phrase | [kc-ready](kc-ready.md) |
| 4 | Add accounts from it, entering the PIN once | [kc-add](kc-add.md) |
| 5 | Unlock the card's wallet in the Signer | [kc-unlock](kc-unlock.md) |
| 6 | Sign a first request, checked in the Signer, approved with the PIN | [kc-sign](kc-sign.md) |

## Extensions (the branch in journeys.yaml)

5a. *PIN accepted?* No: the card blocks after three wrong PINs. -> branch **Card locked: PIN blocked**:
  5a1. See that the PIN is blocked and how many PUK tries are left ([kc-tries](card-locked-pin-blocked--kc-tries.md)).
  5a2. Unblock it with the PUK and set a new PIN ([kc-puk](card-locked-pin-blocked--kc-puk.md)).
  -> **rejoin 6** (kc-sign).

Failure paths seen inside steps on 2026-12-09 (macOS), proposed as extensions:

- 2a. The card was used before (has keys): the Keycard app shows it as "Unknown wallet"; Card administration
  offers Factory reset (needs no PIN, typed RESET). -> rejoin 3.
- 4a. Wrong PIN once: "wrong PIN: 2 tries left", the step stays open. -> retry 4.
- 4b. The card is pulled out mid-step: not run on 2026-12-09 (nobody at the Mac).
- 4c. Forget the wallet: it leaves Keycard and the Signer; nothing on the card is erased (run 2026-12-09).
- 7. Factory reset at the end: two steps, no PIN, type RESET; the card is left not set up (run 2026-12-09).

## Coverage (branches x platforms)

|  | Linux | macOS | Windows | Android | iOS |
|---|---|---|---|---|---|
| Main path, 1-6 | must | must | must | n/a: no build | n/a: no build |
| 5a Card locked: PIN blocked | rotate | rotate | rotate | n/a | n/a |

5a costs a real block of the card (and PUK tries), so `rotate` (proposed). Last run: 2026-12-09, macOS
([run record](../../runs/2026-12-09/j11-keycard-signer-macos.yaml)), ACS ACR39U reader, Keycard 3.1.

## Charter (30 min; session sheet in the run record)

Explore the card's life outside the happy path: a card pulled out or swapped mid-flow, a second card in the
same reader, a reset card whose old wallet is still remembered, the Signer and the Keycard app open in
different orders, a restart while the wallet is unlocked, to discover where the person loses track of which
card, which wallet and which PIN they are dealing with. Tours: saboteur (pull the card), back alley
(Administration before Wallets).

## Change log

- v1 2026-12-09: first draft from the 2026-12-09 macOS run (wave 1, lane k-mac).
