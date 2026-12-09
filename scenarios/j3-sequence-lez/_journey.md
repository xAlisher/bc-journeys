---
id: j3
journey: j3-sequence-lez
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux]
persona: operator
level: user goal
---

# j3 Earn by sequencing LEZ

**Goal (job story).** When my node has earned tokens, I want to stake them as a LEZ sequencer, so I
earn producer rewards on my turns and get the stake back when I leave.

**Persona.** `operator`: runs a node (j4), comfortable with a terminal when a guide says exactly what
to type. **Trigger.** The person reads that anyone with the minimum stake can join the LEZ committee.

**Success guarantee.** Their sequencer's key is accredited on the live LEZ channel, it produces blocks
on its turns, they can see what it earned, and an unstake returns the stake after the exit delay.

**Minimal guarantee.** A failed join leaves the stake where it was (the guide: a stake below the minimum
reverts). Never two nodes with one key (slashed). Not checked: none of this has been run on testnet.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Earn the minimum stake (25 TestToken) | [seq-hold-stake](seq-hold-stake.md) |
| 2 | Move the stake to a LEZ public account | [seq-bridge-stake](seq-bridge-stake.md) |
| 3 | Run a LEZ sequencer | [seq-run](seq-run.md) |
| 4 | Stake and join the committee | [seq-join](seq-join.md) |
| 5 | Earn producer rewards | [seq-earn](seq-earn.md) |

## Extensions

- 4a. The public testnet's joining config isn't published: -> **end** "Can't join" (guide and
  logos-execution-zone#1183, 2026-12-09).
- 3a. The guide builds v0.3.2 while testnet runs 0.4: -> **end** until the guide is updated (logos-docs#679).

## Coverage (branches x platforms)

|  | Linux | macOS | Windows |
|---|---|---|---|
| Main path, 1-5 | must | rotate | n/a: no Blockchain or LEZ Wallet build |

Last run: 2026-12-09, Linux ([run record](../../runs/2026-12-09/j3-sequence-lez-linux.yaml)):
steps 1-2 in the apps (shared with j4), steps 3-5 against the guide only, since step 4 is blocked.

## Charter (30 min; session sheet in the run record)

Once the joining config is published: explore joining, missing a turn, restarting the node, and
unstaking, to discover what an operator can see of their seat. Not run.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 run and the sequencer guide as it stood that day.
