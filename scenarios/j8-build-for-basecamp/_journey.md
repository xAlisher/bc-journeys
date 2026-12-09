---
id: j8
journey: j8-build-for-basecamp
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, windows]
persona: builder
level: user goal
---

# j8 Build for Basecamp

**Goal (job story).** When I decide to build something for Basecamp, I want to know which way in fits
my idea and to have Basecamp and the build tools on my computer, so I can start on my first app.

**Persona.** `builder`: a developer at ease with a terminal, git, Nix and cargo, new to Logos. Follows
docs.logos.co and public repositories only. **Trigger.** The person opens docs.logos.co to build an app.

**Success guarantee.** The person knows which guide to follow, a released Basecamp runs on their
computer, and the build tools the guide names are installed and answer `--version`.

**Minimal guarantee.** Nothing is installed outside the user's own folders; a failed tool install
leaves the released Basecamp working.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Choose what to build (docs: Choose your path, then Integrate Logos into your application) | [bfb-choose](bfb-choose.md) |
| 2 | Install Basecamp to run the app in (docs: Install Logos Basecamp) | [bfb-basecamp](bfb-basecamp.md) |
| 3 | Install the build tools (docs: About Logos Scaffold, Develop a Logos module with Logos Scaffold, Step 1) | [bfb-tools](bfb-tools.md) |

## Extensions

1a. The person reads "Integrate Logos into your application" first: its "Start building" list names
  the core module, C library and C++ UI module guides but not Logos Scaffold. -> they find Scaffold
  in the "Build an app" section of the navigation, rejoin 2.
3a. Nix isn't installed or flakes aren't on: the guides link nixos.org and give the two config lines. -> rejoin 3.

3w. *On Windows:* the Scaffold guide says Unix-only; the core module guide's "Build a Windows package" is the only Windows route:
  `wsl --install -d Ubuntu-24.04` (admin prompt, restart; after the restart the distribution isn't there yet and the command
  must run again), the Nix installer, flakes and the Logos binary cache. -> j9 1a. Run 2026-12-09 Windows.

## Coverage (branches x platforms)

|  | Linux | macOS | Windows |
|---|---|---|---|
| Main path, 1-3 (Scaffold) | must | must | n/a: Scaffold is Unix-only |
| 3w tools via WSL2 (core module guide) | n/a | n/a | must |

Last run: 2026-12-09 Linux ([run](../../runs/2026-12-09/j8-build-for-basecamp-linux.yaml)). macOS not run.

## Charter (30 min; session sheet in the run record)

Explore getting ready to build by the routes the guides don't describe (the crates.io release of
Scaffold instead of the pinned commit, a machine without the Logos binary cache, a machine with less
than 8 GB of memory) to discover how long a first setup really takes and where it fails.
Not run on 2026-12-09.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 Linux run (lane b, wave 1).
- v2 2026-12-09: Windows added from the 2026-12-09 Windows run (lane i, wave 2): the core-module route via WSL2.
