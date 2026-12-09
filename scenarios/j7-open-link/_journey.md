---
id: j7
journey: j7-open-link
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: non-technical
level: user goal
---

# j7 Open a Basecamp link

**Goal (job story).** When a web page offers me a Basecamp app, I want one click to open it in
Basecamp, so I don't have to find and install it myself.

**Persona.** `non-technical`: clicks links in a browser, never a terminal. **Trigger.** A Load app link
on a web page (logos.co/basecamp).

**Success guarantee.** The click opens Basecamp on the app, installs it if needed, and lands in the
app's setup or main screen.

**Minimal guarantee.** A link that can't be followed says why, and nothing is installed without the
person's say.

## Steps drafted so far (Windows, 2026-12-09)

| Step | Scenario |
|---|---|
| First launch picks up the link's request | [ol-keep](ol-keep.md) |
| Open the app | [ol-start-app](ol-start-app.md) |
| Set the app up | [ol-setup](ol-setup.md) |
| Come back to the request after setup | [ol-back](ol-back.md) |
| Download and install Basecamp | [ol-install](ol-install.md) |
| See who runs the repository | [ol-trust](ol-trust.md) |
| Add the repository, with one confirmation | [ol-add-repo](ol-add-repo.md) |
| The app opens with the request filled in | [ol-prefilled](ol-prefilled.md) |
| Check it and confirm | [ol-confirm](ol-confirm.md) |

The other steps (ol-click to ol-install-app) have no scenario yet; their board entries come from
free runs on Linux and Windows.

## Extensions

1a. Windows 0.4.1: no app installs from the catalog (logos-package-downloader#61); the app under test
  (Storage) was installed from a downloaded .lgx with Install Local Package. -> rejoin at ol-start-app

## Coverage (branches x platforms)

|  | Linux | macOS | Windows | Android | iOS |
|---|---|---|---|---|---|
| Basecamp installed, app installed | must | must | must | n/a: no build | n/a: no build |
| No Basecamp yet (ol-keep) | must | must | must | n/a | n/a |
| App not set up (ol-setup, ol-back) | must | must | must | n/a | n/a |

Last runs: Windows 2026-12-09 ([run record](../../runs/2026-12-09/j7-windows.yaml)).

## Change log

- v1 2026-12-09: ol-install, ol-trust, ol-add-repo, ol-prefilled and ol-confirm drafted from the Linux run (lane L, wave 3).
- v1 2026-12-09: first draft, from the Windows run of 2026-12-09 (lane E, wave 1). Not reviewed.
