---
id: j10
journey: j10-send-ethereum
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j10 Send on Ethereum

**Goal (job story).** When I hold ETH, I want to send some to someone from an account whose keys I hold, so I can pay them without a browser extension.

**Persona.** `non-technical`. **Trigger.** The person wants to send ETH or a token.

**Success guarantee.** The ETH arrived at the recipient, approved in the Signer, and shows as confirmed in Activity.

**Minimal guarantee.** Nothing leaves without the person's approval in the Signer; a failed send costs at most its gas.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | eth-install | [eth-install](eth-install.md) |
| 2 | eth-kc-add | [eth-kc-add](eth-kc-add.md) |
| 3 | eth-kc-unlock | [eth-kc-unlock](eth-kc-unlock.md) |
| 4 | eth-keystore | [eth-keystore](eth-keystore.md) |
| 5 | eth-unlock | [eth-unlock](eth-unlock.md) |
| 6 | eth-balances | [eth-balances](eth-balances.md) |
| 7 | eth-rpc-endpoint | [eth-rpc-endpoint](eth-rpc-endpoint.md) |
| 8 | eth-rpc-verified | [eth-rpc-verified](eth-rpc-verified.md) |
| 9 | eth-send | [eth-send](eth-send.md) |
| 10 | eth-review | [eth-review](eth-review.md) |
| 11 | eth-approve | [eth-approve](eth-approve.md) |
| 12 | eth-done | [eth-done](eth-done.md) |

eth-send, eth-review, eth-approve, eth-done are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
