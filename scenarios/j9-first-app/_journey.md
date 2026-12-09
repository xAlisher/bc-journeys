---
id: j9
journey: j9-first-app
version: 1
status: draft
applies_to: {basecamp: ">=0.4.1"}
platforms: [linux, macos]
persona: builder
level: user goal
---

# j9 Build your first app

**Goal (job story).** When my tools are ready, I want to build a small app from the official
template, call one Logos module from it and open it in my own Basecamp, so I know the whole loop works
before I build the real thing.

**Persona.** `builder` (see j8). **Trigger.** j8 is done: Basecamp 0.4.1 and Logos Scaffold installed.

**Success guarantee.** The person's app, built from a template the docs name, opens from the sidebar
of a released Basecamp (the one people will use), and one call to a Logos module from it succeeds.

**Minimal guarantee.** A failed build or install leaves the released Basecamp and its other apps as they were.

## Main path

| # | Step | Scenario |
|---|---|---|
| 1 | Pick how to start (docs: Integrate Logos into your application, About Logos Scaffold) | [fa-start](fa-start.md) |
| 2 | Create a module with Logos Scaffold (docs: Develop a Logos module with Logos Scaffold, Steps 2-4) | [fa-scaffold](fa-scaffold.md) |
| 3 | Use one module's API (docs: Build a Logos module that uses the Chat module API, Steps 1-4 and 8) | [fa-api](fa-api.md) |
| 4 | Install it in Basecamp from the local .lgx (docs: Install and load a module in Basecamp, Install from a local .lgx file; Scaffold guide Step 7) | [fa-load](fa-load.md) |
| 5 | See it work in your Basecamp | [fa-works](fa-works.md) |

## Extensions (the branches in journeys.yaml)

1a. *Use Logos Scaffold?* A core module: -> branch **Build a core module by hand** (fa-core), rejoin 3. Not run on 2026-12-09.
2a. *Does its UI need a C++ backend?* Yes: -> branch **Build a C++ UI module** (fa-cpp), rejoin 3. Not run as its own guide;
  the Chat guide's `ui-qml-backend` template (step 3) is that kind of module.
4a. *Test it before sharing?* Yes: -> branch **Test it before you share it** (fa-test), rejoin 5. Not run on 2026-12-09.

Failure endings seen inside steps (proposed as extensions):

- 2b. Scaffold builds and launches its own Basecamp 0.3.0 (Dev), not the released 0.4.1: the loop runs, but
  on a Basecamp two releases old. The guide's Step 7 builds the portable package for the released one. -> 4.
- 4b. The guide's `nix build .#lgx` makes a development package; the released Basecamp refuses it
  ("Package does not contain variant for platform: linux-x86_64 (package provides: linux-amd64-dev)"). -> build `.#lgx-portable`, rejoin 4.
- 4c. An app whose dependencies (chat_module, delivery_module) aren't installed installs from the local file without them and
  then won't open ("Missing Dependencies", OK only). -> install Chat Module from the catalog, rejoin 5.

## Coverage (branches x platforms)

|  | Linux | macOS |
|---|---|---|
| Main path, 1-5 | must | must |
| 1a core module by hand | rotate | rotate |
| 2a C++ UI module | rotate | rotate |
| 4a test it headlessly | rotate | n/a: the headless kit's macOS mode opens a real window |

Last run: 2026-12-09 Linux ([run](../../runs/2026-12-09/j9-first-app-linux.yaml)).

## Charter (30 min; session sheet in the run record)

Explore the first-app loop by the routes the guides don't describe (the newest template, logos-module-builder 0.4.0,
instead of the pinned 0.3.x ones; a QML file added and not staged; an app renamed from `ui_example`; installing the
dev package into a released Basecamp) to discover which mistakes a builder can make silently. Partly run on
2026-12-09 (the dev package); the rest not run.

## Change log

- v1 2026-12-09: first draft, from the 2026-12-09 Linux run (lane b, wave 1).
