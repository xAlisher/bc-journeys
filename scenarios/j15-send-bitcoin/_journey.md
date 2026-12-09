---
id: j15
journey: j15-send-bitcoin
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j15 Send on Bitcoin

**Goal (job story).** When I hold bitcoin, I want to send some from an account whose keys I hold, so I can pay someone.

**Persona.** `non-technical`. **Trigger.** The person wants to send bitcoin.

**Success guarantee.** The payment is confirmed in Activity, approved in the Signer.

**Minimal guarantee.** Nothing leaves without approval; a failed send costs at most its fee.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | btc-install | [btc-install](btc-install.md) |
| 2 | btc-sources | [btc-sources](btc-sources.md) |
| 3 | btc-node | [btc-node](btc-node.md) |
| 4 | btc-node-pick | [btc-node-pick](btc-node-pick.md) |
| 5 | btc-account | [btc-account](btc-account.md) |
| 6 | btc-history | [btc-history](btc-history.md) |
| 7 | btc-receive | [btc-receive](btc-receive.md) |
| 8 | btc-send | [btc-send](btc-send.md) |
| 9 | btc-approve | [btc-approve](btc-approve.md) |
| 10 | btc-done | [btc-done](btc-done.md) |

btc-send, btc-approve, btc-done are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
