# Basecamp journeys

**Can a person do this in Basecamp today?** Live pages: https://xalisher.github.io/bc-journeys/

Each journey is a goal a real user has (for example, *from install to a first chat message*), split into
steps. Each step gets six user-experience checks, and a journey is as good as its worst step. Every step
names the issue or PR that would turn it green and has its own link (`<journey>.html#<step-id>`), so a
post or issue can point at exactly the step it unblocks.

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

Every check records the date and the Basecamp version it ran against.

A step that differs per operating system (installing, for example) adds an `os:` map with any of
`linux`, `macos`, `windows`. Each OS can carry its own checks, notes, evidence, asks, checked date and
version; anything it leaves out falls back to the step's own. Such a journey gets an OS switcher, and
its status is worked out per OS the same way: as good as its worst step on that OS.

## Relation to journeys.logos.co

[journeys.logos.co](https://journeys.logos.co) tracks whether R&D shipped and documented a capability.
This site checks whether a whole path works end to end for a person, and links each journey to the
journeys.logos.co issues it builds on.

## Updating

```
python3 build.py --refresh      # re-render; --refresh updates issue/PR states via gh
```

Data: `journeys.yaml` (hand-edited).
Corrections and new journeys are welcome as issues or PRs.

## History

`history.json` keeps a dated record per step: a row is added whenever a step's status changes, dated by the step's own `checked` date. Pages show "<status> since <date>" and the transitions. It was backfilled from git on 2026-12-01; never edit past rows.
