---
id: j6
journey: j6-find-community-apps
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j6 Find apps beyond the default catalog

**Goal (job story).** When I hear of apps a community vouches for, I want to add their repository and install from it as easily as from the official catalog, and remove it cleanly.

**Persona.** `non-technical`. **Trigger.** The person comes across a community directory or a link to one.

**Success guarantee.** The community's apps install and update from Basecamp, the person knew who vouches for them before installing, and removing the repository leaves no confusing state.

**Minimal guarantee.** Adding a repository installs nothing by itself; removing it leaves installed apps working and says what happened to them.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Come across a community directory | [find-directory](find-directory.md) |
| 2 | See who runs it and what is signed | [trust-repo](trust-repo.md) |
| 3 | Add a repository and install from it | [add-install](add-install.md) |
| 4 | Keep getting updates | [repo-updates](repo-updates.md) |
| 5 | Remove the repository and its apps | [remove-repo](remove-repo.md) |

## Extensions (the branches in journeys.yaml)

None.



## Change log
- v1 2026-12-09: first draft from the 2026-12-09 Linux run (wave 1, lane A).
