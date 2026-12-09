---
id: j7
journey: j7-open-link
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [macos]
persona: non-technical
level: user goal
---

# j7 Open a link to Basecamp

**Goal (job story).** When I see a Load app link on a web page, I want to click it and land in the right app, set up and ready, whatever I had installed before.

**Persona.** `non-technical`: has a browser and maybe Basecamp. **Trigger.** A Load app link on logos.co/basecamp, or one shared by a friend.

**Success guarantee.** The app the link names is open in Basecamp and set up.

**Minimal guarantee.** Nothing installs without a confirmation, and a link never changes data on its own.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Click a link to an app on a web page | [ol-click](ol-click.md) |
| 2 | Basecamp opens and says what the link asks for | [ol-open](ol-open.md) |
| 3 | Basecamp finds the app that answers the link | [ol-find](ol-find.md) |
| 4 | Install the app | [ol-install-app](ol-install-app.md) |
| 5 | Open the app | [ol-start-app](ol-start-app.md) |
| 6 | Set the app up | [ol-setup](ol-setup.md) |
| 7 | Come back to the request after setup | [ol-back](ol-back.md) |

## Extensions

- After the install the app doesn't open: the person clicks the link again (macOS, Linux). Seen 2026-12-09.
- No Basecamp yet (ol-landing, ol-keep): not run on macOS, Basecamp was installed on the test Mac.

## Coverage (branches x platforms)

|  | Linux | macOS | Windows |
|---|---|---|---|
| Basecamp installed, app not installed | must | must | must |
| App installed | rotate | rotate | rotate |
| No Basecamp yet | must | must (not run) | must |

Last macOS run: 2026-12-09 ([run record](../../runs/2026-12-09/j7-open-link-macos.yaml)), Safari 26 and Chrome, Basecamp 0.4.1 already installed.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 macOS run on Basecamp 0.4.1 (m1). Linux and Windows runs on the board are not yet written up as scenarios here.
