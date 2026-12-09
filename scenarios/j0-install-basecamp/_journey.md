---
id: j0
journey: j0-install-basecamp
version: 2
status: draft
reviewed: {by: alisher, on: 2026-12-09}   # v1 reviewed; v2 awaits review
applies_to: {basecamp: ">=0.4.0"}
platforms: [linux, macos, windows]
persona: newcomer
level: user goal
---

# j0 Install Basecamp

**Goal (job story).** When I've heard about Basecamp, I want to get it running on my computer like any
other app, so I can try the apps it offers; and when a new release comes out, I want to move to it
without losing what I had.

**Persona.** `newcomer`: uses a computer every day, has never used Basecamp, doesn't use a terminal by
choice. **Trigger.** The person decides to try Basecamp (first install), or a new release is out (upgrade).

**Success guarantee.** The target release is installed for this user in a place that survives a
clean-up of the downloads folder, opens from the system's app launcher under its name with its icon,
and lands on the home screen. After an upgrade, the profile, the apps and their data are still there.

**Minimal guarantee.** Whatever fails, the system is left as it was: no half-installed copy that
breaks the next try, an earlier Basecamp still opens, and the profile (keys, apps, settings) is untouched.
On 2026-12-09 the Windows installer kept it ("nothing was changed"); Finder's Replace on macOS removed
0.4.0 before the new copy was in place, so it is not yet checked there (`upgrade` V5).

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Find the download on logos.co | [find-download](find-download.md) |
| 2 | Download the right file | [download-file](download-file.md) |
| 3 | Verify the download | [verify-file](verify-file.md) |
| 4 | Install it: executable, in a stable place | [install-app](install-app.md) |
| 5 | Start it: open Basecamp the way you open other apps | [first-launch](first-launch.md) |
| 6 | Welcome: choose how to start | [welcome](welcome.md) |
| 7 | Home: know what Basecamp is for and what to do first | [home-screen](home-screen.md) |
| 8 | Open it again from the app menu, with its icon | [app-menu](app-menu.md) |

## Extensions (the branches in journeys.yaml)

3a. *First install?* No: Basecamp is already installed. -> branch **Upgrading Basecamp**:
  3a1. Learn there's a new version ([upgrade-notice](upgrading-basecamp--upgrade-notice.md)).
  3a2. Replace the old version ([upgrade](upgrading-basecamp--upgrade.md)).
  3a3. Keep your profile, apps and settings ([upgrade-data](upgrading-basecamp--upgrade-data.md)).
  3a4. Update installed apps and modules ([upgrade-apps](upgrading-basecamp--upgrade-apps.md)).
  -> **rejoin 8** (app-menu).

6a. *Let's go?* No: the person picks Advanced setup. -> branch **Advanced setup**:
  6a1. Choose where apps come from, and go back if needed ([welcome-advanced](advanced-setup--welcome-advanced.md)).
  -> **rejoin 7** (home-screen).

Failure endings seen inside steps, not branches in journeys.yaml (proposed as extensions):

- 5a. The system is below the release's minimum (Linux glibc older than 2.39 or no FUSE 3; an Intel
  Mac, or macOS older than 14): -> **end** "Basecamp can't run on this computer". From the guide's
  prerequisites and troubleshooting; not run on 2026-12-09.
- 7a. Windows: the first action on the home screen, Discover Applications, never loads the catalog
  (logos-package-downloader#61): -> **end** "Can't install any app on Windows". Run 2026-12-09.
- 3a1a. Nothing tells the person a new release is out (all three systems, 2026-12-09): -> **end**
  "Stays on the old version without knowing", unless they hear of it elsewhere and start again at 1.

Open question for review: the branch leaves at step 3 in journeys.yaml, but learning about a new
release (3a1) happens before step 1 in practice. Proposed: leave from step 1 ("Already have
Basecamp?") and rejoin at 8, or keep 3a and read 3a1 as "the notice that started this visit".

## Coverage (branches x platforms)

|  | Linux | macOS | Windows | Android | iOS |
|---|---|---|---|---|---|
| Main path, 1-8 | must | must | must | n/a: no build | n/a: no build |
| 3a Upgrading Basecamp | must | must | must | n/a | n/a |
| 6a Advanced setup | must | must | must | n/a | n/a |

All are `must` on every release: every release is an upgrade for everyone who has
Basecamp, and every new person meets the Welcome choice. Variants per step are in each step's own matrix. Last runs: 2026-12-09
([Linux](../../runs/2026-12-09/j0-linux.yaml), [macOS](../../runs/2026-12-09/j0-macos.yaml),
[Windows](../../runs/2026-12-09/j0-windows.yaml)), ad hoc, before these scenarios existed; steps 5 to 7 and 6a also
[Linux](../../runs/2026-12-09/j0-linux-b.yaml), [macOS](../../runs/2026-12-09/j0-macos-b.yaml),
[Windows](../../runs/2026-12-09/j0-windows-b.yaml) against the draft scenarios.

## Charter (30 min; session sheet in the run record)

Explore installing, moving, starting and replacing Basecamp by the routes the guide doesn't describe
(a file-manager double-click on Linux, a moved or renamed file, a second copy next to the first,
Portable on Windows, the Apps view or Dock on macOS when Basecamp isn't running, an upgrade while the
old one sits in the tray), with a fresh profile and one made by the previous release, to discover what
a newcomer sees when Basecamp won't start, starts twice, or loses its launcher entry.
Tours: saboteur (break the setup), back alley (the routes nobody documents). On 2026-12-09 the
file manager, Portable and the Apps view or Dock start were not tried; a moved file (Linux) and an
upgrade with the old one in the tray (Windows) were seen on one system only.

## Change log

- v1 2026-12-09: first draft, from journeys.yaml and the 2026-12-09 runs on Linux, macOS and Windows.
- v1 reviewed 2026-12-09 by alisher: approved as a whole; thresholds accepted, to be tuned from real runs.
- v2 2026-12-09: onboarding split, decided by Alisher: step 5 (first-launch) is now "Start it"; new steps 6 welcome and 7 home-screen on the main path, and the side path 6a Advanced setup (welcome-advanced), rejoining at 7. App menu becomes step 8; 7a added from the Windows run. Draft, for review.
