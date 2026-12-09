---
id: j5
journey: j5-publish-app
version: 2
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos, windows]
persona: builder
level: user goal
---

# j5 Get your app to people

**Goal (job story).** When my app works in my Basecamp, I want to publish it where another person's
Basecamp can find and install it, signed by me, so people can use it without waiting for the official catalog.

**Persona.** `builder` (see j8). **Trigger.** j9 is done: the app runs in the released Basecamp.

**Success guarantee.** On another, fresh Basecamp, a person adds the builder's repository by its URL,
finds the app, sees who signed it, installs it and opens it.

**Minimal guarantee.** A broken repository or package changes nothing on the other person's Basecamp:
it is listed as unreachable or the install is refused, and their other repositories keep working.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Package the app as a .lgx (docs: LGX package format and bundling reference; Scaffold guide Step 7) | [package](package.md) |
| 2 | Sign it (docs: LGX reference, Signing; logos-package README) | [sign](sign.md) |
| 3 | Publish it in your own repository (docs: LGX reference links the catalog format spec and logos-modules-release-tool on GitHub) | [publish-repo](publish-repo.md) |
| 4 | Share one link that installs it | [share-link](share-link.md) |

The run did step 2 before step 3, because the repository's index is built from the signed file.
journeys.yaml lists publish-repo before sign; proposed: swap them.

## Extensions

1a. The person builds `.#lgx` (as the Chat guide's Step 8 says): the released Basecamp refuses it. -> rebuild `.#lgx-portable`, rejoin 2.
3a. The index is hosted as a GitHub release asset: its icon path is relative, so icons would need the same folder.
   The 2026-12-09 run hosted index.json and icons/ on the repository's main branch instead. Release-asset hosting not run.

1w. *On Windows:* the package is a core module built in WSL2 (j9 1b); `lgx` builds and signs there too. Publishing (3)
  not run on Windows; a fresh Windows Basecamp can't load catalogs (logos-package-downloader#61). Run 2026-12-09 Windows.

## Coverage (branches x platforms)

|  | Linux | macOS | Windows |
|---|---|---|---|
| Main path, 1-3 | must | must | 1-2 must (core module, WSL2); 3 not run |

Last run: 2026-12-09 Linux ([run](../../runs/2026-12-09/j5-publish-app-linux.yaml)), with a throwaway public
repository, https://github.com/xAlisher/journeys-test-catalog.

## Charter (30 min; session sheet in the run record)

Explore publishing by the routes the docs don't describe (the logos-modules-release-base template and its
Actions, a second version of the same app, a package for two platforms with `lgx merge`, a repository that
goes away after people added it) to discover what the other person sees when the publisher changes things.
Not run on 2026-12-09.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 Linux run (lane b, wave 1).
- v2 2026-12-09: Windows added from the 2026-12-09 Windows run (lane i, wave 2): the core-module route via WSL2.
