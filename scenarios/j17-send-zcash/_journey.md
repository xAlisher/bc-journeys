---
id: j17
journey: j17-send-zcash
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j17 Send on Zcash

**Goal (job story).** When I hold Zcash, I want to send some from a shielded balance, so I can pay someone privately.

**Persona.** `non-technical`. **Trigger.** The person wants to send Zcash.

**Success guarantee.** The payment shows in history, with nothing made public that the person did not choose.

**Minimal guarantee.** Nothing leaves without the wallet password; a failed send costs at most its fee.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | zec-install | [zec-install](zec-install.md) |
| 2 | zec-source | [zec-source](zec-source.md) |
| 3 | zec-node | [zec-node](zec-node.md) |
| 4 | zec-node-pick | [zec-node-pick](zec-node-pick.md) |
| 5 | zec-wallet | [zec-wallet](zec-wallet.md) |
| 6 | zec-receive | [zec-receive](zec-receive.md) |
| 7 | zec-shield | [zec-shield](zec-shield.md) |
| 8 | zec-send | [zec-send](zec-send.md) |
| 9 | zec-approve | [zec-approve](zec-approve.md) |
| 10 | zec-done | [zec-done](zec-done.md) |

zec-shield, zec-send, zec-approve, zec-done are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
