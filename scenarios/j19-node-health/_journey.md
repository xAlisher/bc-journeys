---
id: j19
journey: j19-node-health
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: operator
level: user goal
---

# j19 See your modules' metrics on dashboards

**Goal (job story).** When my node runs, I want to see what it and its modules are doing on dashboards on my own computer, so I spot trouble early.

**Persona.** `operator`: runs a node at home, comfortable with a browser dashboard, not with Prometheus configuration. **Trigger.** The person wants to know if their node is healthy.

**Success guarantee.** Dashboards on the person's computer show their node's live numbers, and changes they make to them survive a restart.

**Minimal guarantee.** Nothing is exposed beyond the computer without the person choosing it; a failed download leaves no half-run service.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Have your node running | [mx-node](mx-node.md) |
| 2 | Install the Metrics app | [mx-install](mx-install.md) |
| 3 | Let it fetch Prometheus and Grafana on first open | [mx-download](mx-download.md) |
| 4 | Read the summary | [mx-summary](mx-summary.md) |
| 5 | Open the dashboards in your browser | [mx-dashboards](mx-dashboards.md) |
| 6 | Keep the dashboards you changed after a restart | [mx-keep](mx-keep.md) |

## Extensions (the branches in journeys.yaml)

1a. *Running it in Basecamp?* Command line -> branch **From the command line**: [mx-cli-run](from-the-command-line--mx-cli-run.md), [mx-cli-expose](from-the-command-line--mx-cli-expose.md), [mx-cli-scrape](from-the-command-line--mx-cli-scrape.md). -> rejoin 5



## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
