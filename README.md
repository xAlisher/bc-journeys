# Basecamp Journeys

**Where Basecamp works today, where it breaks, and ideas for what comes next.** Live pages: https://xalisher.github.io/bc-journeys/

Each journey is a goal a real user has (for example, *from install to a first chat message*), split into
steps. Each step gets six user-experience checks, and a journey is as good as its worst step. Every step
names the issue or PR that would turn it green and has its own link (`index.html#<journey>/<step-id>`),
so a post or issue can point at exactly the step it unblocks. Older links of the form
`<journey>.html#<step-id>` still work: they lead to the same step.

Red means a person can't get past that step today. It is not a verdict on any team: many parts move at
once, and most reds sit where two teams' work meets.

## Today and Future

The board reads top to bottom, in one column. **Today** comes first: journeys checked step by step (`group: today`,
the default). Then a line across the board, and **below it, Future:** cards for what isn't built yet
(`group: future`): experiments and directions, not promises (what's committed is on the
[public roadmap](https://roadmap.logos.co)). A future card has a
`stage` instead of a status (`idea`, `prototype`, `proposed` for proposed upstream, `shipped`), a one-line goal
(`value`), `why` Basecamp needs it, `links` (`{url, label, kind}`, kind one of `prototype`, `film`, `issue`,
`pr`, `decision`) and `help` (`{url, label}`: how to help). Its steps are optional and only sketched: they may
carry no check other than `unchecked`, and no check date or version. A shipped card moves above the line,
into Today, with real checks. Future cards get no history and no status posts in the log.

## Tracks

Today's journeys sit on one of two tracks (`track: user`, the default, or `track: builder`), each hanging off
its root journey (`tracks:` in journeys.yaml): people using Basecamp start from Install Basecamp, builders
from Build for Basecamp. The builders' track sits under the users' track, each journey under its root, one per
row; an opened journey spreads out full width in place. A step can hand off to a journey on either track with
`continues_in: <journey id>` (Get your app to people continues in Open a link to Basecamp: the link a builder
shares is the link a person clicks); the board shows it as a "Continues in" link on the card's lower edge and
as a pill at the end of the lane.

## Platforms

The board's platform switcher has All, Linux, macOS, Windows, Android and iOS, each with its count of open
issues; the choice is kept in the URL (`?os=windows`). On All, every card and step shows one dot per
platform (worst status there; hollow where nobody checked; one wide dot where the check was done once and
not split by system). Platforms with `basecamp: false` under `platforms:` in journeys.yaml (Android and iOS:
no Basecamp build yet) show every journey as "Not available", never "Blocked".

Two journey fields say where a journey was checked and where it can be done at all:

- **`checked_on: [linux | macos | windows]`** (on a journey, or on a step to override it; default all three)
  names the systems a step's own checks were run on. On any other desktop system the step shows Not checked,
  with a line saying where its checks were run, unless the step has its own `os:` block there. This keeps a
  run on one computer from reading as a result for all three. history.json stays keyed as before: one record
  per step (per OS only for steps with `os:` blocks), for the runs that happened.
- **`apps: [package names]`** (journey) lists the catalog apps it needs, by package name (`chat_ui`,
  `blockchain_ui`). Where platforms.json (built by `platforms.py` from the official catalog) says one of them
  has "No build" or "Missing modules" on a system, the journey shows **Not available on <system>** there:
  greyed, its own state, never Blocked, and the step sheet names the app and the missing modules. The lint
  rejects a package name the catalog doesn't have. `platforms.html` lists, per app, the journeys that need it.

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

### Target release

`target: "0.4.1"` (top level of journeys.yaml) is the Basecamp release the board is checked against. It is
switched by hand at each release, once the journeys are being rechecked on it. Each check records the
`version` it ran on, and the board compares the two, by exception only:

- The top bar shows the target after the title, and the Today header and the Brief say how many steps were
  last checked on it: "Basecamp 0.4.1 · N of M steps checked on it". M is every step (main and side paths)
  that can be done on the chosen platform (Not available steps don't count); on All, a step counts once, and
  as checked on the target if it was on any desktop system.
- A step last checked on another version gets a muted "on 0.4.0" tag; a journey card with such steps gets
  one tag grouped by version ("3 steps on 0.4.0", or "2 on 0.4.0, 1 on 0.3.2"). Steps on the target, and
  journeys never checked, get none. The step sheet always gives the exact "Checked <date> on Basecamp
  <version>".
- The lint wants a release version (`0.4.1`, three numbers) and, given the release watcher's state
  (`--state`), warns when Basecamp has released something newer than the target.

### Release candidates

A release-candidate pass writes run records `runs/<date>/rc-<journey>-<os>.yaml` (their `build.basecamp.version`
is the candidate, e.g. `0.4.2-rc.2`). They never change journeys.yaml. The version after the title becomes a
switch, kept in the URL (`index.html?v=0.4.2-rc.2`, also `coverage.html?v=...` and `<journey>.html?v=...`):
a step run on the candidate shows its result there; any other keeps the released colour, faded, and its sheet
says why ("Not run on ...: <note>" or "Ran ..., with no grade recorded").
Only a changed grade is marked: ▲ fixed (the step is better and no check is worse), ▼ regressed (any check is
worse). One line under the title counts them per step and system. A step is graded on the candidate only by its
explicit `rc_checks:` in the run record (the six checks); the record's words are shown, never read for a grade.
Steps that couldn't run because modules were held out of the candidate, or for lack of hardware, stay
`status: not_run` with the reason as `note`. Packages refused because their latest version isn't signed are the
candidate as a person gets it: their install checks are graded `block`.

Every check records when it ran and the Basecamp version it ran against. Since 2026-12-09 a run records the time too, as local time with its offset, quoted: `checked: "2026-12-09T12:00+01:00"` (a bare date still works for older entries). The board shows it as "Last run: today 12:00", "yesterday" or a date, in the viewer's own time zone, and "Last run: never" for steps nobody has checked.

A step can link its docs page with `docs:` (one `https://docs.logos.co/` URL or a list); the step sheet
shows "Docs: <page title>". `build.py --refresh` takes the titles from the docs index
(https://docs.logos.co/llms.txt) and the lint warns about a page the index doesn't list, since docs.logos.co
answers every URL, even a missing page.

A branch (a side path) leaves the main path at a question (`from`, `question`) and either comes back
(`rejoin: <step id>`), stops where a person gets stuck (`end: "..."`), or reaches a different, good ending
(`done: "..."`). `answers: [main, side]` names the two answers (default Yes, No).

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
| `index.html` | The board: Today's journeys first, each a lane of steps, then the line and the Future cards; a step opens its six checks, issues, reasons, docs and log | `board.py` from `board/template.html` |
| `index.html#brief` | The Brief: launch readiness per platform, the weekly trend, the fixes that clear the most, what changed this week, what is waiting for a decision, and the direction, on one screen (prints on one A4 landscape page) | `board.py` (data) and `board/template.html` (layout) |
| `brief.html` | A clean link to the Brief: sends the browser to `index.html#brief` | `board.py` |
| `classic/` | The same journeys as plain list pages, one per journey, and the future cards on the index (linked from the board's Views panel) | `build.py` |
| `platforms.html` | Which official apps ship a build for Linux, macOS and Windows | `platforms.py` |
| `coverage.html` | Every step of every journey on Linux, macOS and Windows, one square each, linking to the step | `coverage.py` (run by `board.py`) |
| `<journey>.html` | The old journey links: each sends the browser to the journey (and `#<step-id>`) on the board | `board.py` |

## Updating

```
python3 build.py --refresh      # classic pages and history.json; --refresh updates issue/PR states via gh, and docs titles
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
| proposal | `decisions.yaml`: our idea, prototyped on a public fork or proposed on an open issue; not decided |

`decisions.yaml` is hand-edited and fully public: write entries from public sources only. Each entry has
`id`, `date`, `kind` (decision or proposal), `title`, `body`, `scope` and `links`. A choice still to be made
adds `open: true` and `question:`, the choice itself in one line ("Ship 'Always for this app' while an app's
name is self-declared?"), with no names and no owners. Such an entry shows in the log as "Waiting for a decision"
and on the Brief under Waiting for a decision; once decided, drop `open` and `question` and say in the title and
body what was chosen.

## Brief

`index.html#brief` (or `brief.html`) is one screen for people who want the state in a minute; the "Brief"
button in the top bar opens it. It is worked out by `board.py` from the same data as the board:

- **Launch readiness:** the launch-critical journeys (our proposed list, not a Logos commitment) on Linux, macOS,
  Windows, Android and iOS (main path, as on the board), with one line each saying where it breaks.
- **Trend:** per week (seven days ending on the build day, and each week before it back to the first history
  row), the share of launch-critical step checks that pass, from history.json. A step check is one step on one
  system; it passes when all six checks pass. Also the step checks run in the last seven days.
- **Top fixes:** issues and PRs ranked by the failing checks on launch-critical journeys they are mapped to
  (each ask's `checks:`), with their state: open, merged and not released, or closed while its checks still fail.
- **What changed this week:** status changes, first checks, merges and closures, decisions and releases from the
  last seven days, at most seven lines, launch-critical ones first, newest first; the rest is in the log.
- **Waiting for a decision:** decisions.yaml entries with `open: true`.
- **Direction:** the Future cards by stage, with the Public roadmap link.

It names repos and issues ("waits on basecamp#319"), never teams or owners.
