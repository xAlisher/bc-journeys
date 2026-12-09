---
id: j4
journey: j4-mine-bridge
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: non-technical
level: user goal
---

# j4 Mine tokens and bridge them to LEZ

**Goal (job story).** When I've got Basecamp running, I want my computer to earn test tokens by
running a node, so I can move them to my LEZ account and use them in LEZ apps such as the Logos DEX.

**Persona.** `non-technical`: has Basecamp installed (j0), uses apps from the catalog, doesn't use a
terminal by choice. **Trigger.** The person wants tokens for a LEZ app and hears a node can earn them.

**Success guarantee.** A node of their own is Online and earning; the tokens it earned reach a public
LEZ account in their LEZ Wallet, and the LEZ Wallet shows the new balance.

**Minimal guarantee.** Nothing spends more than the person picked: a deposit that isn't credited
still leaves the rest of the L1 balance as it was, and the node's keys are kept (the app asks to back
them up). Not yet checked: what happens to notes locked by a deposit whose metadata the LEZ can't read
(the guide says they are locked and never credited).

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Run a Logos Blockchain node | [run-node](run-node.md) |
| 2 | Earn test tokens by mining (Empowering claim) | [empowering](empowering.md) |
| 3 | Stake, with no action | [stake](stake.md) |
| 4 | Bridge to LEZ (and back) | [bridge](bridge.md) |

## Extensions

- 4a. LEZ to L1: the LEZ Wallet's Bridge tab offers Withdraw, but its fee review says the transaction
  would revert ("Withdraws are disabled in the current version of LEZ"). -> **end** "Tokens stay on LEZ".
  Seen 2026-12-09.
- 2a. The mined balance is thousands of tiny notes and one transfer spends at most 32: -> Combine
  (self-transfers) first, then rejoin 4. Seen 2026-12-03; not re-run on 0.4.1.
- 4b. Metadata left empty or not 01 00 + initial key: the deposit is submitted and the notes are spent,
  never credited (bridge guide's warning). Not run.

## Coverage (branches x platforms)

|  | Linux | macOS | Windows | Android | iOS |
|---|---|---|---|---|---|
| Main path, 1-4 | must | must | n/a: no Blockchain or LEZ Wallet build | n/a: no build | n/a: no build |
| 4a LEZ to L1 | rotate | rotate | n/a | n/a | n/a |

Last run: 2026-12-09, Linux ([run record](../../runs/2026-12-09/j4-mine-bridge-linux.yaml)), on a
testbed profile carried over from 0.4.0 with a synced, funded node (Quick start on a fresh profile not
re-run). The deposit was credited in the same session, in under 25 minutes.

## Charter (30 min; session sheet in the run record)

Explore the money path between the two apps with a funded node: deposits of one note, many notes and
an exact note; a wrong metadata; a deposit while the node restarts; a withdraw; the LEZ Wallet while a
deposit is pending, to discover where a person loses track of their tokens.
Tours: saboteur (wrong metadata, a stopped node), back alley (the Transfer form, the Explorer). Not run
on 2026-12-09.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 run on Basecamp 0.4.1 (Linux, miner testbed).
