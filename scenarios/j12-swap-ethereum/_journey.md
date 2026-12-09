---
id: j12
journey: j12-swap-ethereum
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j12 Swap on Ethereum

**Goal (job story).** When I hold ETH, I want to swap some for another token on Uniswap, so I can hold or use that token.

**Persona.** `non-technical`. **Trigger.** The person wants another token.

**Success guarantee.** The new token is in the account, approved in the Signer, with the rate and costs seen first.

**Minimal guarantee.** Nothing is swapped without approval; a failed swap costs at most its gas.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | sw-install | [sw-install](sw-install.md) |
| 2 | sw-keycard | [sw-keycard](sw-keycard.md) |
| 3 | sw-keystore | [sw-keystore](sw-keystore.md) |
| 4 | sw-tokens | [sw-tokens](sw-tokens.md) |
| 5 | sw-quote | [sw-quote](sw-quote.md) |
| 6 | sw-review | [sw-review](sw-review.md) |
| 7 | sw-approve | [sw-approve](sw-approve.md) |
| 8 | sw-done | [sw-done](sw-done.md) |

sw-review, sw-approve, sw-done are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
