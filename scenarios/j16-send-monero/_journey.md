---
id: j16
journey: j16-send-monero
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j16 Send on Monero

**Goal (job story).** When I hold Monero, I want to send some privately, so I can pay someone.

**Persona.** `non-technical`. **Trigger.** The person wants to send Monero.

**Success guarantee.** The payment shows in activity.

**Minimal guarantee.** Nothing leaves without the wallet password; a failed send costs at most its fee.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | xmr-install | [xmr-install](xmr-install.md) |
| 2 | xmr-connect | [xmr-connect](xmr-connect.md) |
| 3 | xmr-node | [xmr-node](xmr-node.md) |
| 4 | xmr-node-pick | [xmr-node-pick](xmr-node-pick.md) |
| 5 | xmr-wallet | [xmr-wallet](xmr-wallet.md) |
| 6 | xmr-receive | [xmr-receive](xmr-receive.md) |
| 7 | xmr-send | [xmr-send](xmr-send.md) |
| 8 | xmr-done | [xmr-done](xmr-done.md) |

xmr-send, xmr-done are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
