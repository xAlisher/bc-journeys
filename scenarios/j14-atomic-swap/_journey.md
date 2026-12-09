---
id: j14
journey: j14-atomic-swap
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j14 Swap ETH for LEZ with an atomic swap

**Goal (job story).** When I have test ETH, I want to trade it for LEZ tokens with no one holding both sides, so I can try a trustless swap.

**Persona.** `non-technical`. **Trigger.** The person read about atomic swaps and wants to try one.

**Success guarantee.** The LEZ arrived, the receipt names both transactions, and both can be checked on an explorer.

**Minimal guarantee.** If a swap stops halfway, the time locks give the ETH back from the Refund tab.

## Steps (main path and branches, as in journeys.yaml)

| # | Step | Scenario |
|---|---|---|
| 1 | as-add-repo | [as-add-repo](as-add-repo.md) |
| 2 | as-install | [as-install](as-install.md) |
| 3 | as-setup | [as-setup](as-setup.md) |
| 4 | as-fund | [as-fund](as-fund.md) |
| 5 | as-offer | [as-offer](as-offer.md) |
| 6 | as-watch | [as-watch](as-watch.md) |
| 7 | as-refund | [as-refund](as-refund.md) |
| 8 | as-receipt | [as-receipt](as-receipt.md) |

as-fund, as-offer, as-watch, as-receipt are paused for test funds on 2026-12-09 (see the run record).

## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane F).
