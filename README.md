# Basecamp journeys

**Can a person do this in Basecamp today?** Live pages: https://xalisher.github.io/bc-journeys/

Each journey is a goal a real user has (for example, *from install to a first chat message*), split into
steps. Each step gets six user-experience checks, and a journey is as good as its worst step. Every step
names the issue or PR that would turn it green and has its own link (`index.html#<journey>/<step-id>`),
so a post or issue can point at exactly the step it unblocks. Older links of the form
`<journey>.html#<step-id>` still work: they lead to the same step.

Red means a person can't get past that step today. It is not a verdict on any team: many parts move at
once, and most reds sit where two teams' work meets.

## Checks

| Check | Passes when |
|---|---|
| findable | a new user reaches it from a fresh Basecamp, without pasting a URL |
| installs | installs from the default catalog, dependencies resolve, in reasonable time |
| works | the outcome actually happens |
| understandable | states and errors say what happened and what to do, in user terms |
| documented | the docs match what shipped |
| leads-on | the next step of the journey is reachable from here |

Values: `pass` · `friction` (works, but costs the user) · `block` (can't continue) · `unchecked`.
Step status: any block → red · any friction → yellow · all pass → green · some pass, rest unchecked →
partly checked · nothing checked → not checked.

Every check records when it ran and the Basecamp version it ran against. Since 2026-12-09 a run records the time too, as local time with its offset, quoted: `checked: "2026-12-09T12:00+01:00"` (a bare date still works for older entries). The board shows it as "Last run: today 12:00", "yesterday" or a date, in the viewer's own time zone, and "Last run: never" for steps nobody has checked.

A step that differs per operating system (installing, for example) adds an `os:` map with any of
`linux`, `macos`, `windows`. Each OS can carry its own checks, notes, evidence, asks, reasons, checked
date and version; anything it leaves out falls back to the step's own. Such a journey gets an OS
switcher, and its status is worked out per OS the same way: as good as its worst step on that OS.

## Why a check isn't green

Every check that is `friction` or `block` has an issue mapped to it, a reason, or both (both is best).
A `pass` needs neither.

- **Issues:** each ask (an issue or PR under `asks:`) lists the checks it would turn green:
  `- {url: "…", label: "…", checks: [works, understandable]}`. A related link that turns none green
  has `checks: []`.
- **Reasons:** a step, or one OS of it, maps a check to one short plain sentence (at most 140
  characters, no em dashes) saying what a person hits:
  `reasons: {understandable: "Sends fail silently while the header says Online."}`.
  An `unchecked` check may carry a reason saying why it couldn't be judged ("Can't be checked: the
  catalog doesn't load on Windows, #61"). An OS that doesn't set `reasons` uses the step's.

Both name only the six checks above; any other name is a lint error. `python3 build.py --status`
lists the friction and block checks that have neither, and the build prints them as warnings: they
never stop a publish.

**Links must fit their step.** An issue or PR listed on a step says which checks it fixes there. The lint
(`build.py`, and `--status` under "Links that don't fit their step") flags two cases on every run:
- an open issue whose checks all pass on that step (or with `checks: []`): it fixes nothing there, so drop it
  from that step (or map it to the check it does fix);
- a closed or merged one whose checks still fail: re-check the step once the fix is released, or reopen /
  file a new issue if it didn't cover it.
Links that aren't issues or PRs (a docs page) are left alone, and so are issues mapped to checks nobody has
judged yet.

## Relation to journeys.logos.co

[journeys.logos.co](https://journeys.logos.co) tracks whether R&D shipped and documented a capability.
This site checks whether a whole path works end to end for a person, and links each journey to the
journeys.logos.co issues it builds on.

## Pages

| Page | What it is | Built by |
|---|---|---|
| `index.html` | The board: every journey as a lane of steps; a step opens its six checks, issues, reasons and log | `board.py` from `board/template.html` |
| `classic/` | The same journeys as plain list pages, one per journey (linked from the board's Views panel) | `build.py` |
| `platforms.html` | Which official apps ship a build for Linux, macOS and Windows | `platforms.py` |
| `<journey>.html` | The old journey links: each sends the browser to the journey (and `#<step-id>`) on the board | `board.py` |

## Updating

```
python3 build.py --refresh      # classic pages and history.json; --refresh updates issue/PR states via gh
python3 log.py --refresh        # log.json
python3 platforms.py --refresh  # platforms.html, platforms.json
python3 board.py                # the board (index.html) and the old journey links, from all of the above
```

Data: `journeys.yaml` (hand-edited).
Corrections and new journeys are welcome as issues or PRs.

## History

`history.json` keeps a dated record per step: a row is added whenever a step's status changes, dated by the step's own `checked` date. Pages show "<status> since <date>" and the transitions. It was backfilled from git on 2026-12-01; never edit past rows.

## Log

`log.json` is one feed of dated posts, newest first, built by `python3 log.py` after `build.py`
(`--refresh` updates GitHub dates via `gh`; without it, or when GitHub can't be reached, it uses its
local cache). Every post names the journeys and steps it belongs to.

| Post | From |
|---|---|
| status | `history.json`: each change of a step's status, per OS where the step varies |
| issue | the asks in `journeys.yaml`: when each was filed or opened, closed or merged |
| check | a re-check with its screenshots: the `evidence` files a step (or one OS of it) names |
| release | Basecamp releases since the journeys began, and catalog releases a step was rechecked on |
| decision | `decisions.yaml`: why something was chosen |
| proposal | `decisions.yaml`: an idea prototyped on a public fork, not decided |

`decisions.yaml` is hand-edited and fully public: write entries from public sources only.
